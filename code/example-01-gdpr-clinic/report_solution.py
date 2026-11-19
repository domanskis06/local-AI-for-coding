import csv, sys
from collections import Counter

with open(sys.argv[1], newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

counts = Counter(r["therapist"] for r in rows)
for name, n in counts.items():
    print(name, n)
