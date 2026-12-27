"""python summarize.py scored_think_low.csv results_after.csv"""
import csv, statistics, sys

for name in sys.argv[1:]:
    rows = list(csv.DictReader(open(name, encoding="utf-8-sig")))
    secs = [float(r["seconds"]) for r in rows]
    right = sum(int(r["correct (1/0)"]) for r in rows)
    made = sum(int(r["made_up (1/0)"]) for r in rows)
    print(f"{name}: accuracy {right}/{len(rows)}, average {statistics.mean(secs):.1f}s, "
          f"median {statistics.median(secs):.1f}s, made up {made}/{len(rows)}")
