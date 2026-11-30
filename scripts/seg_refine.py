"""Split oversized sentence pairs where the Hebrew has no full stop (Weiss strings sayings and references together).

A pair longer than --words English words, whose English has two or more sentences, goes to a model with the method of
maagal-tov/scripts/seg_align.py: for each group of English sentences the model copies the first Hebrew words of the
matching Hebrew; the Hebrew is cut where those words are found, in order, so any word can begin a pair.
The extra cut pairs are kept in data/seg/part-NN.refine.json ({row: {he, en hashes, extra: [[he_cut, en_cut]...]}})
and seg_align.py apply adds them to seg.json while the row's text is unchanged.

  py -3.13 -I scripts/seg_refine.py run 0-84 [--words 200] [--model google/gemini-4-argon] [--dry]
Key: openseforim-key.txt beside the repository (never printed)."""
import argparse
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
import seg_align as sa  # noqa: E402
import seg_llm as sl  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"⟦[^⟧]*⟧|\{page:[^}]*\}")

PROMPT = """You align a Hebrew passage with its English translation, sentence by sentence.
The text is I. H. Weiss, Dor Dor ve-Dorshav (19th-century history of rabbinic literature). The Hebrew strings
sayings and source references together with few full stops; the English translates it in order and is cut into
numbered pieces.

Hebrew:
{he}

English pieces:
{en}

Group the English pieces in order, and for each group give the Hebrew words where its translation begins.
Rules:
- The groups cover ALL English pieces E1..E{ne}, in order, with no gap and no overlap. Write E2 or E3-5.
- After '>' copy the FIRST 4 to 6 Hebrew words of the Hebrew that the group translates, exactly as written above.
- The first group starts at the first Hebrew word.
- Make groups as small as possible, but the Hebrew of each group (from its first words up to the next group's first
  words) must be exactly what the English of the group translates. Merge where the order changes.
Answer with ONE line only, for example:
E1 > ויהי ביום השלישי יצאנו | E2-3 > ובערב באנו לעיר | E4 > ושם מצאתי את"""


def norm(w):
    return re.sub(r"[^א-ת0-9]", "", TOKEN.sub("", w))


def he_tokens(he):
    out = []
    for m in re.finditer(r"\S+", he):
        w = m.group(0)
        if TOKEN.fullmatch(w):
            continue
        nw = norm(w)
        if nw:
            out.append((m.start(), nw))
    return out


def find_anchor(toks, anchor, after):
    aw = [x for x in (norm(w) for w in anchor.split()) if x][:6]
    if not aw:
        return None
    for i in range(after + 1, len(toks) - len(aw) + 1):
        if all(toks[i + j][1] == aw[j] for j in range(len(aw))):
            return i
    return None


def resolve(line, he, ne):
    """[(he offset, last E of the previous group)] of the inner cuts; ValueError if the line does not fit."""
    toks = he_tokens(he)
    groups = [g for g in line.split("|") if g.strip()]
    nexte, last, cuts, prev_b = 1, -1, [], 0
    for gi, g in enumerate(groups):
        if ">" not in g:
            raise ValueError(f"group '{g.strip()}' has no '>'")
        l, anchor = g.split(">", 1)
        m = re.fullmatch(r"E(\d+)(?:-E?(\d+))?", l.strip())
        if not m:
            raise ValueError(f"cannot read '{l.strip()}'")
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if a != nexte or b < a or b > ne:
            raise ValueError(f"'{l.strip()}' does not follow on (expected E{nexte}, E1..E{ne})")
        i = 0 if gi == 0 else find_anchor(toks, anchor, last)
        if i is None:
            raise ValueError(f"the Hebrew words '{anchor.strip()}' are not found after the previous group")
        if gi:
            cuts.append((toks[i][0], prev_b))
        last, nexte, prev_b = i, b + 1, b
    if nexte != ne + 1:
        raise ValueError(f"the groups end at E{nexte - 1}, the passage has E1..E{ne}")
    return cuts


def call(model, msgs, key):
    body = {"model": model, "messages": msgs, "temperature": 0, "max_tokens": 4000, "usage": {"include": True}}
    for attempt in range(3):
        r = requests.post("https://openrouter.ai/api/v1/chat/completions", headers={"Authorization": "Bearer " + key},
                          json=body, timeout=600)
        if r.status_code in (401, 402):
            raise SystemExit(f"STOP {r.status_code}: {r.text[:200]}")
        if r.ok and "choices" in r.json():
            d = r.json()
            return (d["choices"][0]["message"].get("content") or ""), float(d.get("usage", {}).get("cost") or 0)
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(r.text[:300])


def clean(text):
    for ln in text.strip().splitlines():
        ln = ln.strip().strip("`").strip()
        if re.match(r"^E\d", ln):
            return ln
    return ""


def refine_pair(model, key, he_seg, en_seg):
    """(extra cuts [(he_local, en_local)], cost, error)."""
    ec = sa.merge_short(en_seg, sa.cuts(en_seg, "en"), 3)
    ep = sa.pieces(en_seg, ec)
    if len(ep) < 2:
        return [], 0.0, "one English sentence"
    b = [0] + ec + [len(en_seg)]
    msgs = [{"role": "user", "content": PROMPT.format(he=sa.readable(he_seg), ne=len(ep),
                                                     en="\n".join(f"E{i}: {p}" for i, p in enumerate(ep, 1)))}]
    cost, err = 0.0, None
    for attempt in range(2):
        reply, c = call(model, msgs, key)
        cost += c
        line = clean(reply)
        try:
            cuts = resolve(line, he_seg, len(ep))
            return [(h, b[e]) for h, e in cuts], cost, None
        except ValueError as e:
            err = str(e)
            msgs += [{"role": "assistant", "content": reply},
                     {"role": "user", "content": f"That line is not valid: {err}. Answer again with ONE valid line."}]
    return [], cost, err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run"])
    ap.add_argument("parts")
    ap.add_argument("--words", type=int, default=200)
    ap.add_argument("--model", default="google/gemini-4-argon")
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    key = (ROOT.parent / "openseforim-key.txt").read_text(encoding="utf-8").strip()
    jobs = []
    for num in sl.parse_parts(a.parts):
        f = sa.SEG / f"part-{num:02d}.seg.json"
        if num not in sa.PARTS or not f.exists():
            continue
        rows = {r: (h, e) for r, h, e in sa.rows_of(num)}
        for rid, s in json.loads(f.read_text(encoding="utf-8"))["rows"].items():
            he, en = rows[rid]
            hb, eb = [0] + s["he_cuts"] + [len(he)], [0] + s["en_cuts"] + [len(en)]
            for g in range(len(eb) - 1):
                en_seg = en[eb[g]:eb[g + 1]]
                if len(en_seg.split()) > a.words:
                    jobs.append((num, rid, hb[g], hb[g + 1], eb[g], eb[g + 1], he, en))
    print(f"{len(jobs)} oversized pairs", flush=True)
    if a.dry:
        return
    found, spent, fails = {}, 0.0, []

    def one(j):
        num, rid, h0, h1, e0, e1, he, en = j
        extra, cost, err = refine_pair(a.model, key, he[h0:h1], en[e0:e1])
        # local offsets -> row offsets; keep only cuts strictly inside the pair
        ex = [(h0 + h, e0 + e) for h, e in extra if 0 < h < h1 - h0 and 0 < e < e1 - e0]
        return j, ex, cost, err

    with ThreadPoolExecutor(a.workers) as ex:
        for f in as_completed([ex.submit(one, j) for j in jobs]):
            j, extra, cost, err = f.result()
            spent += cost
            num, rid = j[0], j[1]
            if err and not extra:
                fails.append((num, rid, err))
            if extra:
                found.setdefault(num, {}).setdefault(rid, []).extend(extra)
    for num, rows in found.items():
        allrows = {r: (h, e) for r, h, e in sa.rows_of(num)}
        f = sa.SEG / f"part-{num:02d}.refine.json"
        old = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
        for rid, extra in rows.items():
            he, en = allrows[rid]
            old[rid] = {"he": sa.h(he), "en": sa.h(en), "extra": sorted(set(map(tuple, extra)))}
        f.write_text(json.dumps(old, ensure_ascii=False, indent=1), encoding="utf-8")
    n = sum(len(x) for r in found.values() for x in r.values())
    print(f"{n} extra cuts in {sum(len(r) for r in found.values())} rows; {len(fails)} pairs not split; ${spent:.3f}")
    for x in fails[:10]:
        print("  not split:", x)


if __name__ == "__main__":
    main()
