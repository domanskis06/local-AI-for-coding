"""Trattoria da Nonna Rosa - double-booking detector (contains a deliberate bug).

Run:  python booking_buggy.py ../data/bookings.csv

Expected: report ONLY bookings where the same table is booked at the same date AND time.
Bug (for the facilitator): it only compares the time, so different tables/days are flagged.
"""
import csv
import sys


def find_double_bookings(rows):
    seen = {}
    conflicts = []
    for row in rows:
        key = row["time"]  # BUG: should be (date, time, table)
        if key in seen:
            conflicts.append((seen[key]["name"], row["name"]))
        else:
            seen[key] = row
    return conflicts


if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for a, b in find_double_bookings(rows):
        print(f"Conflict: {a} <-> {b}")
