"""The unit task of api_units.py (proofread the Hebrew against the scan, translate) through OpenRouter, synchronous.

Same brief, page strips, OCR, JSON schema and check as api_units.py; only the call differs. For vol. 3 and later.

  py -3.13 -I scripts/or_units.py 2 --units 102 --test google/gemini-3.8-flash,anthropic/claude-haiku-5.5
        -> one unit per model, in parallel, written to data/work/test/or-<model>/ only; then scored against the
           final text of that unit (Hebrew character error rate per page, structure check, English length)
  py -3.13 -I scripts/or_units.py 3 --all --model M --workers 8 --max-cost 12
        -> every unit of vol. 3 without data/work/uNNN.json; resumable; stops starting units above --max-cost

Key: C:\\Users\\ezrab\\Ezra Brandt\\Claude\\judaica\\openseforim-key.txt (never printed). Cost: OpenRouter's usage.cost."""
import argparse
import json
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path

import requests

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
import api_units as au  # noqa: E402

ROOT = au.ROOT
WORK, HE, OCR = au.WORK, au.HE, au.OCR
KEY_FILE = ROOT.parent / "openseforim-key.txt"
URL = "https://openrouter.ai/api/v1/chat/completions"
MAXOUT = {"google/gemini-3.8-flash": 65536, "google/gemini-3.5-flash-lite": 65536}
LOCK = threading.Lock()
SPENT = [0.0]
# OpenRouter reserves credit for max_tokens: with little credit left, 128000 is refused (402) although a unit needs
# about 20000 (Argon, vol. 3). --max-tokens lowers it.
MAX_TOKENS = [128000]


def messages(v, u, order, sysp):
    content = []
    for c in au.user_content(v, u, order):
        if c["type"] == "text":
            content.append({"type": "text", "text": c["text"]})
        else:
            content.append({"type": "image_url", "image_url": {"url": "data:image/png;base64," + c["source"]["data"]}})
    return [{"role": "system", "content": sysp}, {"role": "user", "content": content}]


def call(model, msgs, effort, key):
    body = {"model": model, "messages": msgs, "max_tokens": min(MAXOUT.get(model, 128000), MAX_TOKENS[0]),
            "usage": {"include": True},
            "response_format": {"type": "json_schema", "json_schema": {"name": "unit", "strict": True,
                                                                      "schema": au.SCHEMA}}}
    if effort:
        body["reasoning"] = {"effort": effort}
    err = ""
    for attempt in range(3):
        try:
            r = requests.post(URL, headers={"Authorization": "Bearer " + key}, json=body, timeout=3600)
        except requests.RequestException as e:
            err = str(e)
        else:
            if r.status_code in (401, 402):
                raise SystemExit(f"STOP: OpenRouter answered {r.status_code} (key refused or no credit): {r.text[:200]}")
            if r.ok and "choices" in r.json():
                return r.json()
            err = f"HTTP {r.status_code}: {r.text[:400]}"
        time.sleep(10 * (attempt + 1))
    raise RuntimeError(err)


def parse(text):
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t)
    return json.loads(t)


def run_unit(v, u, order, sysp, model, effort, key, test, log):
    n = u["unit"]
    tag = "or-" + model.split("/")[1] + (f"-{effort}" if effort else "")
    d = (WORK / "test" / tag) if test else (WORK / f"u{n:03d}")
    he_dir = (d / "he") if test else HE
    out_json = (d / f"u{n:03d}.json") if test else (WORK / f"u{n:03d}.json")
    he_dir.mkdir(parents=True, exist_ok=True)
    d.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    log(f"u{n:03d} [{tag}] start")
    resp = call(model, messages(v, u, order, sysp), effort, key)
    secs = time.time() - t0
    ch = resp["choices"][0]
    us = resp.get("usage", {})
    c = float(us.get("cost") or 0)
    with LOCK:
        SPENT[0] += c
    raw = ch["message"].get("content") or ""
    (d / f"response_u{n:03d}.json").write_text(json.dumps({"finish": ch.get("finish_reason"), "usage": us, "cost": c,
                                                           "seconds": round(secs), "text": raw},
                                                          ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        data = parse(raw)
    except (json.JSONDecodeError, ValueError) as e:
        log(f"u{n:03d} [{tag}] FAILED: no JSON ({ch.get('finish_reason')}, {e}); {secs:.0f} s, ${c:.3f}")
        return tag, None, c, secs
    for p in data["pages"]:
        if p["stem"] in set(u["pages"]):
            (he_dir / f"{p['stem']}.txt").write_text(p["text"].rstrip("\n") + "\n", encoding="utf-8")
    out = au.to_unit(u, data, model)
    out["seconds"], out["cost"] = round(secs), round(c, 4)
    out_json.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    probs = au.check(u, out, he_dir)
    log(f"u{n:03d} [{tag}] done in {secs:.0f} s, in {us.get('prompt_tokens')} out {us.get('completion_tokens')} "
        f"(reasoning {us.get('completion_tokens_details', {}).get('reasoning_tokens')}), ${c:.3f}; "
        + (f"CHECK: {' | '.join(probs)}" if probs else "check OK"))
    return tag, out, c, secs


def norm(t):
    t = t.split("\n---\n")[0]
    t = re.sub(r"^@.*$", "", t, flags=re.M)
    return re.sub(r"\s+", " ", re.sub(r"[^\u05d0-\u05ea0-9\"'.,:;()\s]", "", t)).strip()


def cer(a, b):
    a, b = norm(a), norm(b)
    sm = SequenceMatcher(None, a, b, autojunk=False)
    return 1 - sm.ratio()


def score(v, u, tag):
    d = WORK / "test" / tag
    ref_u = json.loads((WORK / f"u{u['unit']:03d}.json").read_text(encoding="utf-8"))
    f = d / f"u{u['unit']:03d}.json"
    if not f.exists():
        return f"{tag}: no output"
    out = json.loads(f.read_text(encoding="utf-8"))
    cs, base = [], []
    for s in u["pages"]:
        ref = (HE / f"{s}.txt").read_text(encoding="utf-8")
        p = d / "he" / f"{s}.txt"
        cs.append(cer(p.read_text(encoding="utf-8"), ref) if p.exists() else 1.0)
        base.append(cer((OCR / f"weiss-v{v}" / f"{s}.txt").read_text(encoding="utf-8"), ref))
    en_len = sum(len(r["en"]) for r in out["rows"]) + sum(len(x["en"]) for x in out["footnotes"])
    ref_len = sum(len(r["en"]) for r in ref_u["rows"]) + sum(len(x["en"]) for x in ref_u["footnotes"])
    probs = au.check(u, out, d / "he")
    return (f"{tag}: Hebrew error {sum(cs) / len(cs):.2%} (OCR {sum(base) / len(base):.2%}); rows {len(out['rows'])}/"
            f"{len(ref_u['rows'])}, notes {len(out['footnotes'])}/{len(ref_u['footnotes'])}; English length "
            f"{en_len / max(1, ref_len):.2f} of final; ⚠ {sum(len(r['notes']) for r in out['rows'])}; "
            f"check problems {len(probs)}; {out.get('seconds')} s, ${out.get('cost')}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vol", type=int)
    ap.add_argument("--units", type=int, nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--test", help="comma list of models (optionally model:effort); writes to data/work/test/ only")
    ap.add_argument("--model")
    ap.add_argument("--effort")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--max-cost", type=float, default=5.0)
    ap.add_argument("--score", action="store_true", help="only score the test outputs again")
    ap.add_argument("--max-tokens", type=int, default=128000)
    a = ap.parse_args()
    MAX_TOKENS[0] = a.max_tokens
    meta = json.loads((WORK / f"units-v{a.vol}.json").read_text(encoding="utf-8"))
    units, order = meta["units"], meta["stems"]
    (ROOT / "logs").mkdir(exist_ok=True)
    fh = open(ROOT / "logs" / f"or_units_v{a.vol}_{datetime.now():%Y-%m-%d_%H%M}.log", "a", encoding="utf-8")

    def log(msg):
        line = f"{datetime.now():%H:%M:%S} {msg}"
        with LOCK:
            print(line, flush=True)
            fh.write(line + "\n")
            fh.flush()

    sel = [u for u in units if a.all or u["unit"] in (a.units or [])]
    if a.test:
        specs = [(s.split(":")[0], s.split(":")[1] if ":" in s else None) for s in a.test.split(",")]
        if not a.score:
            key, sysp = KEY_FILE.read_text(encoding="utf-8").strip(), au.system_prompt()
            jobs = [(u, m, e) for u in sel for m, e in specs]
            with ThreadPoolExecutor(len(jobs)) as ex:
                futs = {ex.submit(run_unit, a.vol, u, order, sysp, m, e, key, True, log): (u["unit"], m) for u, m, e in jobs}
                for f in as_completed(futs):
                    try:
                        f.result()
                    except Exception as e:  # noqa: BLE001
                        log(f"{futs[f]}: FAILED {e}")
            log(f"test spent ${SPENT[0]:.3f}")
        for u in sel:
            for m, e in specs:
                log(score(a.vol, u, "or-" + m.split("/")[1] + (f"-{e}" if e else "")))
        return
    key, sysp = KEY_FILE.read_text(encoding="utf-8").strip(), au.system_prompt()
    todo = [u for u in sel if not (WORK / f"u{u['unit']:03d}.json").exists()]
    log(f"vol. {a.vol}: {len(todo)} units to do with {a.model}, effort {a.effort}, {a.workers} workers, max ${a.max_cost}")
    with ThreadPoolExecutor(a.workers) as ex:
        futs = {}
        for u in todo:
            futs[ex.submit(run_unit, a.vol, u, order, sysp, a.model, a.effort, key, False, log)] = u["unit"]
        for f in as_completed(futs):
            try:
                f.result()
            except Exception as e:  # noqa: BLE001
                log(f"u{futs[f]:03d}: FAILED {e}")
            if SPENT[0] > a.max_cost:
                log(f"STOP: spent ${SPENT[0]:.2f} > ${a.max_cost}; units not started are left for the next run")
                ex.shutdown(cancel_futures=True)
                break
    log(f"done: ${SPENT[0]:.2f}")


if __name__ == "__main__":
    main()
