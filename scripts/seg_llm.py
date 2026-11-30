"""Sentence alignment by a model on OpenRouter (GitHub openseforim/openseforim.github.io#18), synchronous calls.

  py -3.13 -I scripts/seg_llm.py run --model google/gemini-3.8-flash --parts 30-56 [--out data/seg] [--workers 6]
  py -3.13 -I scripts/seg_llm.py score --gold DIR --test DIR --parts 25,41

`run`: for every paragraph row of a part that has more than one piece on a side (the pieces of seg_align.py), the
model gets the numbered Hebrew and English pieces and answers with one line of groups, `H1=E1 | H2-3=E2 | ...`.
The line is checked with the rules of seg_align.py apply (cover all pieces, in order); a failed line is sent back
once with the error. Rows with one piece on one side need no call (one group). Every answer is appended to
OUT/llm/part-NN.jsonl at once, so a stopped run starts again where it stopped; parts with OUT/part-NN.align.txt are
skipped. At the end of a part, OUT/part-NN.align.txt is written (rows that failed twice stay one paragraph).
Then run `seg_align.py apply NN` (only when OUT is data/seg).

Key: C:\\Users\\ezrab\\Ezra Brandt\\Claude\\judaica\\openseforim-key.txt (never printed). Cost per call from
OpenRouter's usage.cost; the run stops when the total passes --budget (dollars)."""
import argparse
import json
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

import requests

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
import seg_align as sa  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
KEY_FILE = ROOT.parent / "openseforim-key.txt"
URL = "https://openrouter.ai/api/v1/chat/completions"
LOCK = threading.Lock()
SPENT = [0.0]

PROMPT = """You align a Hebrew paragraph with its English translation, sentence by sentence.
The text is from I. H. Weiss, Dor Dor ve-Dorshav (19th-century rabbinic history). The English translates the Hebrew
paragraph in order, but the translator sometimes split one Hebrew sentence in two, joined two, or moved a clause.

Hebrew pieces:
{he}

English pieces:
{en}

Group the pieces into translation pairs. Rules:
- Groups cover ALL Hebrew pieces H1..H{nh} and ALL English pieces E1..E{ne}, in order, with no gap and no overlap.
- Each group has at least one H and one E piece. Write a range as H2-4 or E5-6, a single piece as H2 or E5.
- Make groups as small as possible, but the English of a group must translate exactly the Hebrew of that group.
  If material crosses a boundary or the order changes, merge into a bigger group. Never force a wrong 1:1 pair.
- Footnote calls are ⟦N⟧ in the Hebrew and {{STEM:N}} in the English; they help to match.

Answer with ONE line only, nothing else, for example:
H1=E1 | H2-3=E2 | H4=E3-4"""


def log(msg, fh=None):
    line = f"{datetime.now():%H:%M:%S} {msg}"
    print(line, flush=True)
    if fh:
        fh.write(line + "\n")
        fh.flush()


def check(line, nh, ne):
    """None if the line is a valid alignment of nh x ne pieces, else the error."""
    groups = [g for g in line.split("|") if g.strip()]
    if not groups:
        return "no groups"
    nexth = nexte = 1
    for g in groups:
        if "=" not in g:
            return f"group '{g.strip()}' has no '='"
        l, r = g.split("=", 1)
        ranges = []
        for s, side, n in ((l, "H", nh), (r, "E", ne)):
            m = re.fullmatch(rf"{side}(\d+)(?:-{side}?(\d+))?", s.strip())
            if not m:
                return f"cannot read '{s.strip()}'"
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            if not 1 <= a <= b <= n:
                return f"{s.strip()} is outside {side}1..{side}{n}"
            ranges.append((a, b))
        (ha, hz), (ea, ez) = ranges
        if ha != nexth or ea != nexte:
            return f"group '{g.strip()}' does not follow on (expected H{nexth} and E{nexte})"
        nexth, nexte = hz + 1, ez + 1
    if nexth != nh + 1 or nexte != ne + 1:
        return f"the groups end at H{nexth - 1}/E{nexte - 1}, the row has H{nh}/E{ne}"
    return None


def clean(text):
    """The answer line from a model reply (drop code fences, labels, extra lines)."""
    for ln in text.strip().splitlines():
        ln = ln.strip().strip("`").strip()
        ln = re.sub(r"^u\d+\s*:\s*", "", ln)
        if re.match(r"^H\d", ln):
            return ln
    return text.strip().splitlines()[0] if text.strip() else ""


def call(model, messages, reasoning, key):
    body = {"model": model, "messages": messages, "temperature": 0, "usage": {"include": True}}
    if reasoning:
        body["reasoning"] = {"effort": reasoning} if reasoning != "off" else {"enabled": False}
    for attempt in range(4):
        try:
            r = requests.post(URL, headers={"Authorization": "Bearer " + key}, json=body, timeout=600)
        except requests.RequestException as e:
            err = str(e)
        else:
            if r.status_code == 402:
                raise SystemExit("STOP: OpenRouter says the key has no credit left (402)")
            if r.status_code == 401:
                raise SystemExit("STOP: OpenRouter refused the key (401)")
            if r.ok:
                d = r.json()
                if "choices" in d:
                    u = d.get("usage", {})
                    return (d["choices"][0]["message"].get("content") or ""), float(u.get("cost") or 0), u
                err = str(d)[:300]
            else:
                err = f"HTTP {r.status_code}: {r.text[:300]}"
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(err)


def do_row(model, reasoning, key, rid, hp, ep):
    nh, ne = len(hp), len(ep)
    he = "\n".join(f"H{i}: {sa.readable(p)}" for i, p in enumerate(hp, 1))
    en = "\n".join(f"E{i}: {p}" for i, p in enumerate(ep, 1))
    messages = [{"role": "user", "content": PROMPT.format(he=he, en=en, nh=nh, ne=ne)}]
    cost, t0, line, err = 0.0, time.time(), "", None
    for attempt in range(2):
        reply, c, _ = call(model, messages, reasoning, key)
        cost += c
        line = clean(reply)
        err = check(line, nh, ne)
        if not err:
            break
        messages += [{"role": "assistant", "content": reply},
                     {"role": "user", "content": f"That line is not valid: {err}. Answer again with ONE valid line."}]
    return {"row": rid, "nh": nh, "ne": ne, "line": line if not err else None, "error": err, "cost": cost,
            "secs": round(time.time() - t0, 1), "model": model}


def parse_parts(s):
    out = []
    for x in s.split(","):
        a, _, b = x.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


def run(a):
    key = KEY_FILE.read_text(encoding="utf-8").strip()
    out = Path(a.out)
    (out / "llm").mkdir(parents=True, exist_ok=True)
    logdir = ROOT / "logs"
    logdir.mkdir(exist_ok=True)
    fh = open(logdir / f"seg_llm_{datetime.now():%Y-%m-%d_%H%M}.log", "a", encoding="utf-8")
    log(f"model {a.model}, reasoning {a.reasoning}, parts {a.parts}, out {out}, budget ${a.budget}", fh)
    total_rows = 0
    only = set(Path(a.rows).read_text(encoding="utf-8").split()) if a.rows else None
    for num in parse_parts(a.parts):
        if num not in sa.PARTS:
            continue
        alf = out / f"part-{num:02d}.align.txt"
        if alf.exists() and not a.force:
            log(f"part {num}: {alf.name} exists, skipped", fh)
            continue
        cache = out / "llm" / f"part-{num:02d}.jsonl"
        done = {}
        if cache.exists():
            for ln in cache.read_text(encoding="utf-8").splitlines():
                d = json.loads(ln)
                if d.get("model") == a.model:
                    done[d["row"]] = d
        rows = sa.rows_of(num)
        jobs, lines = [], {}
        for rid, he, en in rows:
            hc, ec = sa.split_row(he, en)
            hp, ep = sa.pieces(he, hc), sa.pieces(en, ec)
            if len(hp) == 1 and len(ep) == 1:
                continue
            if len(hp) == 1 or len(ep) == 1:
                lines[rid] = f"H1{'-' + str(len(hp)) if len(hp) > 1 else ''}=E1{'-' + str(len(ep)) if len(ep) > 1 else ''}"
                continue
            if only is not None and f"{num}:{rid}" not in only:
                continue
            if rid in done:
                if done[rid]["line"]:
                    lines[rid] = done[rid]["line"]
                continue
            jobs.append((rid, hp, ep))
        log(f"part {num}: {len(rows)} paragraph rows, {len(jobs)} calls to make, {len(done)} cached", fh)
        with ThreadPoolExecutor(a.workers) as ex, open(cache, "a", encoding="utf-8") as cf:
            futs = {ex.submit(do_row, a.model, a.reasoning, key, rid, hp, ep): rid for rid, hp, ep in jobs}
            for f in as_completed(futs):
                try:
                    d = f.result()
                except RuntimeError as e:
                    log(f"part {num} {futs[f]}: FAILED call: {e}", fh)
                    continue
                with LOCK:
                    cf.write(json.dumps(d, ensure_ascii=False) + "\n")
                    cf.flush()
                    SPENT[0] += d["cost"]
                    total_rows += 1
                if d["line"]:
                    lines[d["row"]] = d["line"]
                    log(f"part {num} {d['row']} ({d['nh']}H/{d['ne']}E): ok, {d['secs']}s, ${d['cost']:.4f}; "
                        f"total ${SPENT[0]:.3f}", fh)
                else:
                    log(f"part {num} {d['row']}: INVALID twice ({d['error']}), stays one paragraph", fh)
                if SPENT[0] > a.budget:
                    log(f"STOP: spent ${SPENT[0]:.3f} > budget ${a.budget}", fh)
                    ex.shutdown(cancel_futures=True)
                    sys.exit(1)
        order = [rid for rid, _, _ in rows]
        alf.write_text("".join(f"{rid}: {lines[rid]}\n" for rid in order if rid in lines), encoding="utf-8")
        log(f"part {num}: wrote {alf} ({len(lines)} rows); spent so far ${SPENT[0]:.3f}", fh)
    log(f"done: {total_rows} calls, ${SPENT[0]:.3f}", fh)


def cutset(line):
    """The set of (H end, E end) cut points of an alignment line (the row end is not a cut)."""
    groups = [g for g in line.split("|") if g.strip()]
    cs = []
    for g in groups[:-1]:
        l, r = g.split("=", 1)
        cs.append((int(re.findall(r"\d+", l)[-1]), int(re.findall(r"\d+", r)[-1])))
    return set(cs)


def read_align(f):
    d = {}
    if f.exists():
        for ln in f.read_text(encoding="utf-8").splitlines():
            ln = ln.split("#")[0].strip()
            if ln:
                rid, rest = ln.split(":", 1)
                d[rid.strip()] = rest.strip()
    return d


def merge(a):
    """--a DIR --b DIR [--c DIR]: rows where A and B agree are taken; where they differ, C's line is taken if C has
    the row (else the row stays one paragraph). Without --c, the rows to settle are written to --rows-out
    ('part:row' per line). Writes --out/part-NN.align.txt."""
    out, todo, stats = Path(a.out), [], {"agree": 0, "c": 0, "open": 0}
    for num in parse_parts(a.parts):
        A, B = read_align(Path(a.a) / f"part-{num:02d}.align.txt"), read_align(Path(a.b) / f"part-{num:02d}.align.txt")
        C = read_align(Path(a.c) / f"part-{num:02d}.align.txt") if a.c else {}
        if not A and not B:
            continue
        lines = {}
        for rid in sorted(set(A) | set(B), key=lambda r: int(r[1:])):
            if A.get(rid) and B.get(rid) and cutset(A[rid]) == cutset(B[rid]):
                lines[rid] = A[rid]; stats["agree"] += 1
            elif rid in C:
                lines[rid] = C[rid]; stats["c"] += 1
            else:
                todo.append(f"{num}:{rid}"); stats["open"] += 1
        (out / f"part-{num:02d}.align.txt").write_text("".join(f"{r}: {l}\n" for r, l in lines.items()),
                                                     encoding="utf-8")
    if a.rows_out:
        Path(a.rows_out).write_text("\n".join(todo) + "\n", encoding="utf-8")
    print(f"merge: {stats['agree']} rows agree, {stats['c']} settled by C, {stats['open']} open; open rows -> {a.rows_out}")


def score(a):
    tp = fp = fn = rows = exact = missing = 0
    for num in parse_parts(a.parts):
        g, t = read_align(Path(a.gold) / f"part-{num:02d}.align.txt"), read_align(Path(a.test) / f"part-{num:02d}.align.txt")
        for rid, gl in g.items():
            rows += 1
            if rid not in t:
                missing += 1
                fn += len(cutset(gl))
                continue
            gs, ts = cutset(gl), cutset(t[rid])
            tp += len(gs & ts); fp += len(ts - gs); fn += len(gs - ts)
            exact += gs == ts
    p = tp / (tp + fp) if tp + fp else 0
    r = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * p * r / (p + r) if p + r else 0
    print(f"{a.test}: rows {rows}, exact {exact}, missing {missing}; cuts P {p:.3f} R {r:.3f} F1 {f1:.3f} "
          f"(tp {tp}, fp {fp}, fn {fn})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "score", "merge"])
    ap.add_argument("--rows", help="run: only these rows, a file of 'part:row' lines (from merge --rows-out)")
    ap.add_argument("--rows-out")
    ap.add_argument("--a")
    ap.add_argument("--b")
    ap.add_argument("--c")
    ap.add_argument("--model")
    ap.add_argument("--parts", required=True)
    ap.add_argument("--out", default=str(sa.SEG))
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--reasoning", default=None, help="low / medium / high / off (default: the model's own)")
    ap.add_argument("--budget", type=float, default=3.0)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--gold")
    ap.add_argument("--test")
    a = ap.parse_args()
    {"run": run, "score": score, "merge": merge}[a.cmd](a)
