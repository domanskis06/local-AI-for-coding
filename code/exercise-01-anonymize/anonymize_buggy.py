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
