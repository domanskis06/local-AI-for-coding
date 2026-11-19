"""Exercise 1 solution.  Run: python anonymize_solution.py appointments.csv appointments_anon.csv"""
import csv, sys


def anonymize(rows):
    out = []
    for i, row in enumerate(rows, start=1):
        new_row = dict(row)
        new_row["patient_name"] = f"P{i:02d}"
        new_row["phone"] = ""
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
        print("Usage: python anonymize_solution.py appointments.csv appointments_anon.csv")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
