"""Summarize the two public CSVs offline. No key or third-party packages required."""
import csv
import statistics
from pathlib import Path
from itertools import product

def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def summarize(path):
    rows = read(path)
    scenarios = list(product(("static","script"), ("false","auto","true")))
    if sorted((r["fixture"],r["mode"],int(r["round"])) for r in rows) != [
        (f,m,i) for f,m in sorted(scenarios) for i in range(1,7)
    ]:
        raise ValueError("Expected 6 complete rounds with no duplicates")
    for fixture,mode in scenarios:
        group = [r for r in rows if (r["fixture"],r["mode"]) == (fixture,mode)]
        credits = sum(int(r["charged"]) for r in group) if all(r["charged"] for r in group) else None
        yield (fixture,mode,sum(int(r["match"]) for r in group),
               sum(r["runtime"]=="browser" for r in group),credits,
               statistics.median(int(r["elapsed_ms"]) for r in group))

if __name__=="__main__":
    base=Path(__file__).resolve().parent
    print("fixture,mode,matches,browser_calls,credits,median_ms")
    for row in summarize(base/"observations.csv"):
        print(",".join(map(str,row)))
    print("dataset,keyed_rows,removed_pct")
    for r in read(base/"listings.csv"):
        removed=int(r["removed"])
        total=removed+int(r["kept"])
        print(f"{r['dataset']},{total},{100*removed/total:.2f}")
