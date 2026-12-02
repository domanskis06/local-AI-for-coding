# Example 3 - Offline clinic: write a quick script

Scenario: the clinic's Wi-Fi and internet are down, so the SMS reminder system does not work. Reception must call tomorrow's patients by phone and needs a printable list - now. No Google, no Stack Overflow, no cloud AI - only the local model.

Paste into Ollama (everything is already inside):

```
Write a short Python script. It reads the CSV file given as the first command line argument (sys.argv[1]) with csv.DictReader.
For each row print exactly one line in this format:
Call: <patient_name> (<phone>), <appointment_date> at <appointment_time> with <therapist>
Example line: Call: Anna Blu (+39 000), 2026-01-01 at 08:00 with Dr. X
The script must start with: import csv, sys
Use ONE print() with an f-string per row, no extra text.
The CSV header is:
patient_name,phone,appointment_date,appointment_time,therapist,reason
Start your answer with the line "Here is your script:", then the full script in ONE code block, nothing else.
```

Save the script as `reminders.py` and run:  `python reminders.py appointments.csv`   (Mac/Linux: `python3`)

Expected first line: `Call: Marco Rossi (+39 331 000 1111), 2026-12-14 at 09:00 with Dr. Bianchi`
