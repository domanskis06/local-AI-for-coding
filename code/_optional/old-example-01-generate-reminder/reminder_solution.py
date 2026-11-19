"""Example 1 solution.  Run: python reminder_solution.py appointments.csv"""
import csv, sys
from collections import Counter
from datetime import datetime


def reminder_line(row):
    d = datetime.strptime(row["appointment_date"], "%Y-%m-%d").strftime("%d/%m/%Y")
    return (
        f"Hello {row['patient_name']}, reminder with {row['therapist']} "
        f"on {d} at {row['appointment_time']}."
    )


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    lines = [reminder_line(r) for r in rows]
    with open("reminders_out.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Total reminders: {len(lines)}")
    for t, n in sorted(Counter(r["therapist"] for r in rows).items()):
        print(f"{t}: {n}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python reminder_solution.py appointments.csv")
        sys.exit(1)
    main(sys.argv[1])
