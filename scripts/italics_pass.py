"""Italicize transliterated Hebrew and Aramaic in the English of the work units (vol. 3 first), by a model on
OpenRouter, with a mechanical check: the answer is used only if, with all asterisks removed, it is the same text
character for character, the asterisks pair up, and every italic span of the input is still there.

  py -3.13 -I scripts/italics_pass.py --units 202 203 --model M --out DIR     (test: writes DIR/uNNN.json only)
  py -3.13 -I scripts/italics_pass.py --vol 3 --model M --apply              (writes data/work/uNNN.json)

Kept in roman (the convention of vols. 1-2): names of people and places, tractate and book names (book titles are
already italic), and naturalized terms: halakhah, aggadah, midrash, baraita, Mishnah, Talmud, Gemara, Torah, Tannaim,
Amoraim, Geonim, Rabbi, Rav, Nasi, Exilarch, yeshivah, Sanhedrin, Shema, amen, kabbalah and their plurals.
Key: openseforim-key.txt beside the repository (never printed)."""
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
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"
KEY = (ROOT.parent / "openseforim-key.txt").read_text(encoding="utf-8").strip()
LOCK = threading.Lock()

PROMPT = """This is a paragraph of an English translation of a 19th-century Hebrew history of rabbinic literature.
Put *asterisks* around every transliterated Hebrew or Aramaic word or phrase that is quoted or used as a foreign word:
technical terms (*sevarah*, *shemu'ah*, *petiḥah*), words discussed as words (the word *itmar*), and quoted Talmudic
or midrashic expressions (*ka-amar*, *de-khativ*, *lo shanu*, *terumat ma'aser*). One pair of asterisks around a
whole phrase.

Do NOT italicize: names of people or places (R. Yoḥanan, Sura); names of tractates or books (Pesaḥim, Genesis
Rabbah); these naturalized words: halakhah, halakhot, aggadah, aggadot, midrash, midrashim, baraita, baraitot, Mishnah,
mishnah, Mishnayot, mishnayot, Talmud, Gemara, Torah, Tanna, Tannaim, Amora, Amoraim, Geonim, Gaon, Rabbi, Rav,
Rabban, Nasi, Exilarch, yeshivah, Sanhedrin, Shema, amen, kabbalah. Do not italicize English words. Words already in
*asterisks* stay so.

Change NOTHING else: not one letter, space or punctuation mark. Return only the paragraph.

Paragraph:
{text}"""


def strip(t):
    return t.replace("*", "")


def spans(t):
    return re.findall(r"\*([^*]+)\*", t)


def valid(old, new):
    if strip(new) != strip(old):
        return "text changed"
    if new.count("*") % 2:
        return "unpaired asterisk"
    have = spans(new)
    for s in spans(old):
        if s not in have and not any(s in h for h in have):
            return f"lost italic {s!r}"
    return None


def call(model, text):
    body = {"model": model, "messages": [{"role": "user", "content": PROMPT.format(text=text)}], "temperature": 0,
            "max_tokens": max(2000, len(text)), "usage": {"include": True}}
    for attempt in range(3):
        r = requests.post("https://openrouter.ai/api/v1/chat/completions", headers={"Authorization": "Bearer " + KEY},
                          json=body, timeout=600)
        if r.status_code in (401, 402):
            raise SystemExit(f"STOP {r.status_code}: {r.text[:200]}")
        if r.ok and "choices" in r.json():
            d = r.json()
            return (d["choices"][0]["message"].get("content") or "").strip(), float(d.get("usage", {}).get("cost") or 0)
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(r.text[:300])


def one(model, text):
    """(new text or None, cost, reason)."""
    if not re.search(r"[a-z]", text):
        return text, 0.0, None
    new, cost = call(model, text)
    new = re.sub(r"^```\w*\n?|\n?```$", "", new).strip()
    why = valid(text, new)
    if why:
        new2, c2 = call(model, text)
        new2 = re.sub(r"^```\w*\n?|\n?```$", "", new2).strip()
        cost += c2
        why = valid(text, new2)
        new = new2
    return (None if why else new), cost, why


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--units", type=int, nargs="*")
    ap.add_argument("--vol", type=int)
    ap.add_argument("--model", required=True)
    ap.add_argument("--out")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--workers", type=int, default=10)
    a = ap.parse_args()
    if a.vol:
        meta = json.loads((WORK / f"units-v{a.vol}.json").read_text(encoding="utf-8"))
        nums = [u["unit"] for u in meta["units"]]
    else:
        nums = a.units
    out = Path(a.out) if a.out else WORK
    out.mkdir(parents=True, exist_ok=True)
    log = open(ROOT / "logs" / f"italics_{datetime.now():%Y-%m-%d_%H%M}.log", "a", encoding="utf-8")
    jobs, units = [], {}
    for n in nums:
        d = json.loads((WORK / f"u{n}.json").read_text(encoding="utf-8"))
        units[n] = d
        for kind in ("rows", "footnotes"):
            for i, r in enumerate(d.get(kind, [])):
                jobs.append((n, kind, i, r["en"]))
    spent, fails, added = [0.0], [], [0]
    with ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(one, a.model, t): (n, kind, i, t) for n, kind, i, t in jobs}
        for f in as_completed(futs):
            n, kind, i, t = futs[f]
            try:
                new, c, why = f.result()
            except Exception as e:  # noqa: BLE001
                new, c, why = None, 0.0, f"call failed: {e}"
            with LOCK:
                spent[0] += c
                if new is None:
                    fails.append((n, kind, i, why))
                    log.write(f"u{n} {kind}[{i}]: kept as it was ({why})\n")
                else:
                    added[0] += len(spans(new)) - len(spans(t))
                    units[n][kind][i]["en"] = new
    for n, d in units.items():
        if a.apply or a.out:
            if a.apply and not a.out:
                d.setdefault("edits", []).append(f"{datetime.now():%d-%b-%Y}: transliterations italicized "
                                                 f"(scripts/italics_pass.py, {a.model})")
            (out / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    msg = (f"{len(jobs)} rows and notes, {added[0]} italic spans added, {len(fails)} kept as they were "
           f"(check failed), ${spent[0]:.3f}")
    print(msg)
    log.write(msg + "\n")
    for x in fails[:10]:
        print("  kept:", x)


if __name__ == "__main__":
    main()
