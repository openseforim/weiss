"""Send the work units of a volume to the Claude API (Opus 5.5): proofread the Hebrew against the scan and translate.

The same task as the Claude Code subagents of vol. 1 (scripts/BRIEF.md), but one Messages API call per unit: the page
images go in as strips, the OCR and the style model as text, and the answer comes back as JSON (structured output).

  py -3.13 scripts/api_units.py 2 --units 102            -> one unit (the pilot)
  py -3.13 scripts/api_units.py 2 --all --workers 4      -> every unit of vol. 2 that has no data/work/uNNN.json yet
  py -3.13 scripts/api_units.py 2 --check                -> check the finished units again (no API call)

Key: the environment variable ANTHROPIC_API_KEY. The script always calls https://api.anthropic.com.
Writes: data/he/STEM.txt per page, data/work/uNNN.json (the format of scripts/BRIEF.md, section 4),
data/work/uNNN/response.json (raw answer and usage), logs/api_vV_<date>.log. Resumable: finished units are skipped."""
import argparse
import base64
import io
import json
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"
HE = ROOT / "data" / "he"
EN = ROOT / "data" / "en"
OCR = ROOT.parent / "openseforim-scans" / "kaggle" / "merged"
MODEL = "claude-opus-5-5"
# $ per million tokens: input, output, cache write (5 min), cache read
PRICES = {"claude-opus-5-5": (4.0, 20.0, 5.0, 0.20), "claude-sonnet-5-5": (2.0, 10.0, 2.5, 0.10),
          "claude-haiku-5-5": (0.10, 0.50, 0.125, 0.01)}
SHORT = {"opus": "claude-opus-5-5", "sonnet": "claude-sonnet-5-5", "haiku": "claude-haiku-5-5"}
STRIPS, OVERLAP, WIDTH = 4, 90, 1568

LOCK = threading.Lock()
LOG = None


def log(msg):
    line = f"{datetime.now():%H:%M:%S} {msg}"
    with LOCK:
        print(line, flush=True)
        LOG.write(line + "\n")
        LOG.flush()


NOTE = {"type": "object", "additionalProperties": False, "required": ["n", "he", "note"],
        "properties": {"n": {"type": "string"}, "he": {"type": "string"}, "note": {"type": "string"}}}
SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["pages", "rows", "footnotes", "report"],
    "properties": {
        "pages": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["stem", "text"],
            "properties": {"stem": {"type": "string"}, "text": {"type": "string"}}}},
        "rows": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["start", "kind", "en", "notes"],
            "properties": {"start": {"type": "string"}, "kind": {"type": "string", "enum": ["h", "p"]},
                           "en": {"type": "string"}, "notes": {"type": "array", "items": NOTE}}}},
        "footnotes": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["page", "n", "en", "notes"],
            "properties": {"page": {"type": "string"}, "n": {"type": "string"}, "en": {"type": "string"},
                           "notes": {"type": "array", "items": NOTE}}}},
        "report": {"type": "string"},
    },
}

API_NOTE = """# How this brief applies to you (you work through the API, not in a shell)

The brief below was written for agents with file tools. You have no tools. Read it with these changes:

- The page images are attached to the user message as horizontal strips (each page cut into {strips} strips with a
  small overlap, top to bottom), each strip labelled with its page stem. You cannot enlarge further: read carefully,
  and mark a word you cannot read with ⚠ and a note.
- The style model (`v1_02_03.txt` and the start of `part-01`) is given below, after the brief.
- Do not write files, scripts or crops. Instead return ONE JSON object (the schema is enforced):
  `pages`: one entry per page of your unit (not the next unit's page), `stem` and `text` = the whole content of
  `data/he/STEM.txt` in the format of section 1; `rows` and `footnotes` as in section 4, except that `notes` is a list
  of `{{"n": "1", "he": ..., "note": ...}}`; `report` as in section 4.
- The final self-check of section 4: do it yourself before you answer (⚠n and notes match; every `{{STEM:N}}` token
  has a call `N)` on that page and the reverse; every footnote of your pages appears once; no OCR line lost or doubled).
- The work is in five volumes. Your unit may be from vol. 2 or later: page stems then start `v2_` etc., and the
  page numbering of that volume starts again. Everything in the brief about vol. 1 holds for the other volumes.
- If a paragraph or footnote runs past the next unit's page, the OCR text of the following pages is given (text only,
  no image): use it to finish the paragraph, and say in the report that those lines were not checked on the scan.
"""


def strips(stem):
    from PIL import Image
    im = Image.open(ROOT / "data" / "pages" / stem.split("_")[0] / f"{stem}.png").convert("L")
    w, h = im.size
    step = (h - OVERLAP) / STRIPS
    out = []
    for k in range(STRIPS):
        top = int(k * step)
        bot = min(h, int(top + step + OVERLAP))
        s = im.crop((0, top, w, bot))
        if w > WIDTH:
            s = s.resize((WIDTH, round(s.height * WIDTH / w)), Image.LANCZOS)
        buf = io.BytesIO()
        s.save(buf, format="PNG", optimize=True)
        out.append(base64.standard_b64encode(buf.getvalue()).decode("ascii"))
    return out


def system_prompt():
    brief = (ROOT / "scripts" / "BRIEF.md").read_text(encoding="utf-8")
    he_model = (HE / "v1_02_03.txt").read_text(encoding="utf-8")
    en = (EN / "part-01.en.txt").read_text(encoding="utf-8").split("\n\n")
    fn = (EN / "part-01.fn.en.txt").read_text(encoding="utf-8").split("\n\n")
    return (API_NOTE.format(strips=STRIPS) + "\n\n" + brief
            + "\n\n# Style model\n\n## data/he/v1_02_03.txt\n\n" + he_model
            + "\n\n## data/en/part-01.en.txt (first two paragraphs)\n\n" + "\n\n".join(en[:2])
            + "\n\n## data/en/part-01.fn.en.txt (start)\n\n" + "\n\n".join(fn[:3]))


def user_content(v, u, order):
    inp = (WORK / f"u{u['unit']:03d}" / "input.txt").read_text(encoding="utf-8")
    kind = {"text": "an ordinary text unit", "front": "the front matter unit (title page and table of contents)",
            "index": "the index unit"}[u["kind"]]
    content = [{"type": "text", "text": f"Unit {u['unit']} ({kind}), vol. {v}. Your pages: {', '.join(u['pages'])}."
                + (f" Next unit's page: {u['next']}." if u.get("next") else "")}]
    for s in u["pages"] + ([u["next"]] if u.get("next") else []):
        for k, b64 in enumerate(strips(s), 1):
            content.append({"type": "text", "text": f"Page {s}, strip {k} of {STRIPS}"
                            + (" (next unit's page)" if s == u.get("next") else "")})
            content.append({"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": b64}})
    content.append({"type": "text", "text": "## input.txt (Kraken OCR, not corrected)\n\n" + inp})
    if u.get("next"):
        i = order.index(u["next"])
        extra = []
        for s in order[i + 1:i + 3]:
            t = (OCR / f"weiss-v{v}" / f"{s}.txt").read_text(encoding="utf-8")
            extra.append(f"=== page {s} (OCR only, no image)\n{t}")
        if extra:
            content.append({"type": "text", "text": "## Following pages, OCR only (to finish a long paragraph)\n\n"
                            + "\n".join(extra)})
    content.append({"type": "text", "text": "Proofread and translate this unit now, following the brief, and return "
                    "the JSON object."})
    return content


def cost(us, model=MODEL):
    pi, po, pw, pr = PRICES[model]
    cw = getattr(us, "cache_creation_input_tokens", 0) or 0
    cr = getattr(us, "cache_read_input_tokens", 0) or 0
    return (us.input_tokens * pi + us.output_tokens * po + cw * pw + cr * pr) / 1e6


def to_unit(u, data, model=MODEL):
    def nd(lst):
        return {str(x["n"]): {"he": x["he"], "note": x["note"]} for x in lst}
    return {"unit": u["unit"], "pages": u["pages"],
            "rows": [{"start": r["start"], "kind": r["kind"], "en": r["en"], "notes": nd(r["notes"])} for r in data["rows"]],
            "footnotes": [{"page": f["page"], "n": f["n"], "en": f["en"], "notes": nd(f["notes"])} for f in data["footnotes"]],
            "report": data["report"], "by": f"api {model}"}


def check(u, out, he_dir=HE):
    """Problems in a finished unit (list of strings)."""
    probs = []
    for kind, items in (("row", out["rows"]), ("note", out["footnotes"])):
        for i, r in enumerate(items):
            marks = set(re.findall(r"⚠(\d+)", r["en"]))
            if marks != set(r["notes"]):
                probs.append(f"{kind} {i}: ⚠ marks {sorted(marks)} but notes {sorted(r['notes'])}")
    calls = {}
    for s in u["pages"]:
        p = he_dir / f"{s}.txt"
        if not p.exists():
            probs.append(f"no Hebrew file {s}")
            continue
        body, _, notes = p.read_text(encoding="utf-8").partition("\n---\n")
        # a number before ')' is a call only if the page has a footnote with that number (else a reference)
        calls[s] = set(re.findall(r"(\d+|\*)\)", body)) & set(re.findall(r"^(\d+|\*)\)", notes, re.M))
    tokens = {}
    for r in out["rows"]:
        for s, n in re.findall(r"\{(v\d+_\d+_\d+):(\d+|\*)\}", r["en"]):
            tokens.setdefault(s, set()).add(n)
    for s in u["pages"]:
        miss = calls.get(s, set()) - tokens.get(s, set())
        extra = tokens.get(s, set()) - calls.get(s, set())
        if miss:
            probs.append(f"{s}: calls without a token {sorted(miss)} (fine only if in the paragraph continued at the top)")
        if extra:
            probs.append(f"{s}: tokens without a call {sorted(extra)}")
    for s in u["pages"]:
        p = he_dir / f"{s}.txt"
        if not p.exists():
            continue
        parts = p.read_text(encoding="utf-8").split("\n---\n")
        if len(parts) > 1:
            nums = set(re.findall(r"^(\d+|\*)\)", parts[1], re.M))
            have = {f["n"] for f in out["footnotes"] if f["page"] == s}
            if nums - have:
                probs.append(f"{s}: footnotes not translated {sorted(nums - have)}")
    return probs


def run_unit(client, v, u, order, sysp, effort, model=MODEL, tag=None):
    """tag=None: the real run. tag='opus-medium' etc.: a test, written to data/work/test/TAG/ only."""
    n = u["unit"]
    d = WORK / f"u{n:03d}"
    he_dir, out_json = HE, WORK / f"u{n:03d}.json"
    if tag:
        d = WORK / "test" / tag
        he_dir, out_json = d / "he", d / f"u{n:03d}.json"
        he_dir.mkdir(parents=True, exist_ok=True)
    name = f"u{n:03d}" + (f"[{tag}]" if tag else "")
    t0 = time.time()
    log(f"{name} start ({len(u['pages'])} pages, {model}, effort {effort})")
    with client.messages.stream(**params(v, u, order, sysp, effort, model)) as stream:
        msg = stream.get_final_message()
    return finish(u, msg, model, d, he_dir, out_json, name, time.time() - t0)


def params(v, u, order, sysp, effort, model=MODEL):
    # 64000 was too small: 16 of 30 vol. 2 units with footnotes stopped at max_tokens (30-Nov-2026)
    return dict(model=model, max_tokens=128000,
                system=[{"type": "text", "text": sysp, "cache_control": {"type": "ephemeral"}}],
                messages=[{"role": "user", "content": user_content(v, u, order)}],
                output_config={"effort": effort, "format": {"type": "json_schema", "schema": SCHEMA}})


def finish(u, msg, model, d, he_dir, out_json, name, seconds, factor=1.0):
    """Write the Hebrew pages, the unit JSON and response.json from one answer; factor 0.5 for a batch."""
    c = cost(msg.usage, model) * factor
    raw = "".join(b.text for b in msg.content if b.type == "text")
    (d / "response.json").write_text(json.dumps({"stop_reason": msg.stop_reason, "usage": msg.usage.to_dict(),
                                                 "cost": c, "text": raw}, ensure_ascii=False, indent=1),
                                     encoding="utf-8")
    if msg.stop_reason != "end_turn":
        log(f"{name} FAILED stop_reason={msg.stop_reason} ${c:.2f}")
        return c, False
    data = json.loads(raw)
    mine = set(u["pages"])
    for p in data["pages"]:
        if p["stem"] in mine:
            (he_dir / f"{p['stem']}.txt").write_text(p["text"].rstrip("\n") + "\n", encoding="utf-8")
    out = to_unit(u, data, model)
    out["seconds"], out["cost"] = round(seconds), round(c, 3)
    out_json.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    probs = check(u, out, he_dir)
    us = msg.usage
    log(f"{name} done in {seconds:.0f} s: {len(out['rows'])} rows, {len(out['footnotes'])} notes, "
        f"in {us.input_tokens} + cache {us.cache_read_input_tokens or 0}/{us.cache_creation_input_tokens or 0}, "
        f"out {us.output_tokens}, ${c:.2f}" + (f"; CHECK: {' | '.join(probs)}" if probs else "; check OK"))
    return c, True


def main():
    global LOG
    ap = argparse.ArgumentParser()
    ap.add_argument("vol", type=int)
    ap.add_argument("--units", type=int, nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--effort", default="high")
    ap.add_argument("--max-cost", type=float, default=150.0, help="stop starting new units above this spend ($)")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--test", help="comma list of model:effort (opus, sonnet, haiku), run in parallel on --units "
                    "and written to data/work/test/MODEL-EFFORT/, e.g. opus:medium,sonnet:high")
    ap.add_argument("--batch-send", action="store_true", help="send --units / --all as Message Batches (half price)")
    ap.add_argument("--batch-size", type=int, default=30, help="units per batch (each unit is about 6 MB)")
    ap.add_argument("--batch-fetch", action="store_true", help="show the batches; write the results of ended ones")
    ap.add_argument("--batch-wait", action="store_true", help="--batch-fetch every 2 minutes until all have ended")
    ap.add_argument("--batch-cancel", metavar="BATCH_ID", help="cancel a batch (canceled requests are not billed)")
    a = ap.parse_args()
    (ROOT / "logs").mkdir(exist_ok=True)
    LOG = open(ROOT / "logs" / f"api_v{a.vol}_{datetime.now():%Y-%m-%d_%H%M}.log", "a", encoding="utf-8")
    meta = json.loads((WORK / f"units-v{a.vol}.json").read_text(encoding="utf-8"))
    units, order = meta["units"], meta["stems"]
    if a.check:
        for u in units:
            p = WORK / f"u{u['unit']:03d}.json"
            if p.exists():
                probs = check(u, json.loads(p.read_text(encoding="utf-8")))
                log(f"u{u['unit']:03d}: " + (" | ".join(probs) if probs else "OK"))
        return
    if a.test:
        import anthropic
        client = anthropic.Anthropic(base_url="https://api.anthropic.com", max_retries=4, timeout=1800)
        sysp = system_prompt()
        jobs = [(u, SHORT[m], e, f"{m}-{e}") for u in units if u["unit"] in (a.units or [])
                for m, e in (x.split(":") for x in a.test.split(","))]
        log(f"test: {len(jobs)} runs in parallel")
        total = 0.0
        with ThreadPoolExecutor(max_workers=len(jobs)) as ex:
            futs = {ex.submit(run_unit, client, a.vol, u, order, sysp, e, m, t): t for u, m, e, t in jobs}
            for f in as_completed(futs):
                try:
                    total += f.result()[0]
                except Exception as ex_:
                    log(f"[{futs[f]}] FAILED {type(ex_).__name__}: {ex_}")
        log(f"END test: total ${total:.2f}")
        return
    if a.batch_cancel:
        import anthropic
        client = anthropic.Anthropic(base_url="https://api.anthropic.com", max_retries=4, timeout=1800)
        b = client.messages.batches.cancel(a.batch_cancel)
        log(f"cancel {a.batch_cancel}: {b.processing_status}; the wait command writes what finished, then send "
            f"the rest again with --all --batch-send")
        return
    if a.batch_send or a.batch_fetch or a.batch_wait:
        import anthropic
        client = anthropic.Anthropic(base_url="https://api.anthropic.com", max_retries=4, timeout=1800)
        state_p = WORK / f"batches-v{a.vol}.json"
        state = json.loads(state_p.read_text(encoding="utf-8")) if state_p.exists() else {}
        byid = {u["unit"]: u for u in units}
        if a.batch_send:
            pending = {n for b in state.values() if not b.get("fetched") for n in b["units"]}
            todo = [u for u in units if (a.all or u["unit"] in (a.units or []))
                    and not (WORK / f"u{u['unit']:03d}.json").exists() and u["unit"] not in pending]
            log(f"batch send: {len(todo)} units, {a.batch_size} per batch, effort {a.effort}")
            sysp = system_prompt()
            for i in range(0, len(todo), a.batch_size):
                chunk = todo[i:i + a.batch_size]
                reqs = [{"custom_id": f"u{u['unit']:03d}", "params": params(a.vol, u, order, sysp, a.effort)}
                        for u in chunk]
                b = client.messages.batches.create(requests=reqs)
                disk = json.loads(state_p.read_text(encoding="utf-8")) if state_p.exists() else {}
                disk[b.id] = {"units": [u["unit"] for u in chunk], "created": f"{datetime.now():%Y-%m-%d %H:%M}",
                              "effort": a.effort}
                state_p.write_text(json.dumps(disk, indent=1), encoding="utf-8")
                log(f"sent batch {b.id}: units {chunk[0]['unit']}-{chunk[-1]['unit']} ({len(chunk)})")
            return
        while True:
            open_ = 0
            # read the list again each round: another command may have sent a batch meanwhile
            state = json.loads(state_p.read_text(encoding="utf-8")) if state_p.exists() else {}
            for bid, info in state.items():
                if info.get("fetched"):
                    continue
                b = client.messages.batches.retrieve(bid)
                rc = b.request_counts
                log(f"{bid} ({info['units'][0]}-{info['units'][-1]}): {b.processing_status}, processing "
                    f"{rc.processing}, succeeded {rc.succeeded}, errored {rc.errored}, expired {rc.expired}")
                if b.processing_status != "ended":
                    open_ += 1
                    continue
                spent, bad = 0.0, []
                for r in client.messages.batches.results(bid):
                    n = int(r.custom_id[1:])
                    if r.result.type != "succeeded":
                        bad.append(n)
                        log(f"u{n:03d} FAILED in batch: {r.result.type}")
                        continue
                    try:
                        c, ok = finish(byid[n], r.result.message, MODEL, WORK / f"u{n:03d}", HE,
                                       WORK / f"u{n:03d}.json", f"u{n:03d}", 0, factor=0.5)
                        spent += c
                        if not ok:
                            bad.append(n)
                    except Exception as e:
                        bad.append(n)
                        log(f"u{n:03d} FAILED reading the answer: {type(e).__name__}: {e}")
                info.update(fetched=f"{datetime.now():%Y-%m-%d %H:%M}", cost=round(spent, 2), failed=bad)
                disk = json.loads(state_p.read_text(encoding="utf-8"))
                disk[bid] = info
                state_p.write_text(json.dumps(disk, indent=1), encoding="utf-8")
                state = disk
                log(f"{bid}: written, ${spent:.2f}, failed {bad} (send them again with --batch-send --units ...)")
            total = sum(i.get("cost", 0) for i in state.values())
            log(f"{open_} batches still open; fetched batches cost ${total:.2f} in all")
            if not a.batch_wait or open_ == 0:
                return
            time.sleep(120)
    todo = [u for u in units if (a.all or u["unit"] in (a.units or []))
            and not (WORK / f"u{u['unit']:03d}.json").exists()]
    log(f"vol. {a.vol}: {len(todo)} units to do, {a.workers} workers, effort {a.effort}, model {MODEL}")
    if not todo:
        return
    import anthropic
    client = anthropic.Anthropic(base_url="https://api.anthropic.com", max_retries=4, timeout=1800)
    sysp = system_prompt()
    spent, done, failed = 0.0, 0, []
    stop = threading.Event()

    def job(u):
        if stop.is_set():
            return u, 0.0, None
        try:
            return (u, *run_unit(client, a.vol, u, order, sysp, a.effort))
        except anthropic.AuthenticationError:
            stop.set()
            log("STOP: the API key was refused (401). Check ANTHROPIC_API_KEY.")
            return u, 0.0, False
        except anthropic.PermissionDeniedError as e:
            stop.set()
            log(f"STOP: permission denied (403): {e.message}")
            return u, 0.0, False
        except anthropic.BadRequestError as e:
            if "credit" in str(e.message).lower() or "billing" in str(e.message).lower():
                stop.set()
                log(f"STOP: NOTICE FOR THE OWNER: the account balance is too low: {e.message}")
            else:
                log(f"u{u['unit']:03d} FAILED bad request: {e.message}")
            return u, 0.0, False
        except Exception as e:  # network, 5xx after retries, JSON
            log(f"u{u['unit']:03d} FAILED {type(e).__name__}: {e}")
            return u, 0.0, False

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = [ex.submit(job, u) for u in todo]
        for f in as_completed(futs):
            u, c, ok = f.result()
            spent += c
            if ok:
                done += 1
            elif ok is False:
                failed.append(u["unit"])
            if spent > a.max_cost and not stop.is_set():
                stop.set()
                log(f"STOP: spend ${spent:.2f} is above --max-cost {a.max_cost}; no new units started")
            log(f"progress {done}/{len(todo)} done, {len(failed)} failed, ${spent:.2f} so far")
    log(f"END: {done}/{len(todo)} units done, failed {failed}, total ${spent:.2f}"
        + ("" if done == len(todo) else "  (INCOMPLETE: run the same command again to resume)"))


if __name__ == "__main__":
    main()
