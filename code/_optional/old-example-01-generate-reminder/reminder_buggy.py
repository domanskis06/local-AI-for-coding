"""Example 1: clinic reminders + summary.  Run: python reminder_buggy.py appointments.csv"""
import csv, sys
from collections import Counter
from datetime import datetime


def reminder_line(row):
    # Bug: date stays YYYY-MM-DD
    return (
        f"Hello {row['patient_name']}, reminder with {row['therapist']} "
        f"on {row['appointment_date']} at {row['appointment_time']}."
    )


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    lines = [reminder_line(r) for r in rows]
    # Bug: prints lines; no reminders_out.txt; no per-therapist counts
    for line in lines:
        print(line)
    print(f"Total reminders: {len(lines)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python reminder_buggy.py appointments.csv")
        sys.exit(1)
    main(sys.argv[1])
