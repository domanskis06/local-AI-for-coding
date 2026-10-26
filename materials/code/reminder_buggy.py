"""Physiotherapy studio - appointment reminder script (contains a deliberate bug).

Run:  python reminder_buggy.py ../data/appointments.csv

Exercise: find and fix the bug WITH the help of your local LLM.
Hint for the facilitator: the date format string is wrong (day and month swapped).
"""
import csv
import sys
from datetime import datetime


def build_reminder(row):
    # CSV dates look like 2026-12-14 (YYYY-MM-DD)
    date = datetime.strptime(row["appointment_date"], "%Y-%d-%m")
    nice_date = date.strftime("%d/%m/%Y")
    return (
        f"Hello {row['patient_name']}, this is a reminder of your appointment "
        f"with {row['therapist']} on {nice_date} at {row['appointment_time']}."
    )


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            print(build_reminder(row))


if __name__ == "__main__":
    main(sys.argv[1])
