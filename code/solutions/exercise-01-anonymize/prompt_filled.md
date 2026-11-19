# Filled prompt for Exercise 1

Copy everything in the block into Ollama (tested: works with qwen2.5-coder:3b).

```text
Fix this anonymizer. Change only anonymize().
It must: read argv[1], write argv[2]; patient_name = P01, P02, P03, ...
(one per row: use enumerate(rows, start=1) and f"P{i:02d}");
phone = "" in every row; keep other columns. stdlib only.

Observed bugs / errors:
Every row has patient_name P01 and phones are still filled. Expected P01, P02, P03... and empty phone.

Code:
"""Exercise 1: anonymize CSV.  Run: python anonymize_buggy.py appointments.csv appointments_anon.csv"""
import csv, sys


def anonymize(rows):
    out = []
    code = "P01"  # Bug: same code for every row; phone not cleared
    for row in rows:
        new_row = dict(row)
        new_row["patient_name"] = code
        out.append(new_row)
    return out


def main(src, dst):
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    anon = anonymize(rows)
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(anon)
    print(f"Wrote {len(anon)} rows to {dst}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python anonymize_buggy.py appointments.csv appointments_anon.csv")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])

Reply with the full corrected script only, no explanation.
```
