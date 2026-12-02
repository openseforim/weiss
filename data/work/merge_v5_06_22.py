import json, sys
sys.stdout.reconfigure(encoding="utf-8")
he = open("data/he/v5_06_22.txt", encoding="utf-8").read().rstrip("\n")
rest = open("data/work/u423/v5_06_22.rest.txt", encoding="utf-8").read().strip("\n")
assert "ספר שנים ועשרים" not in he
body, notes = he.split("\n---\n", 1)
open("data/he/v5_06_22.txt", "w", encoding="utf-8").write(body + "\n\n" + rest + "\n---\n" + notes + "\n")
u = json.load(open("data/work/u422.json", encoding="utf-8"))
r = json.load(open("data/work/u423/rows-v5_06_22.json", encoding="utf-8"))
assert not any(x["start"] == "v5_06_22:17" for x in u["rows"])
u["rows"] += r["rows"]; u["footnotes"] += r.get("footnotes", [])
json.dump(u, open("data/work/u422.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("merged", len(r["rows"]), "rows")
