"""PhD researcher Magda - survey averages (contains a deliberate bug).

Run:  python survey_average_buggy.py ../data/survey.csv

Bug (for the facilitator): empty answers are counted as 0, which lowers the averages.
Correct behaviour: ignore empty answers.
"""
import csv
import sys


def averages(rows):
    questions = [c for c in rows[0].keys() if c.startswith("q")]
    result = {}
    for q in questions:
        values = [int(r[q]) if r[q] else 0 for r in rows]  # BUG: empty -> 0
        result[q] = sum(values) / len(values)
    return result


if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for q, avg in averages(rows).items():
        print(f"{q}: {avg:.2f}")
