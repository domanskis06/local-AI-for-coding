import csv, sys

with open(sys.argv[1], newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        print(f"Call: {r['patient_name']} ({r['phone']}), {r['appointment_date']} at {r['appointment_time']} with {r['therapist']}")
