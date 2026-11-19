# Example 1 - Patient data (GDPR): fix a script

Run first:  python report_buggy.py appointments.csv   -> KeyError: 'doctor'

Paste into Ollama (code is already inside):

```
Fix this Python script. Error: KeyError: 'doctor'
The column 'doctor' does not exist. Use the real column name from this header:
 patient_name,phone,appointment_date,appointment_time,therapist,reason
Change only that word. Keep everything else. Start your answer with the line "Here is your script:", then the full script in ONE code block, nothing else.

import csv, sys
from collections import Counter

with open(sys.argv[1], newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

counts = Counter(r["doctor"] for r in rows)
for name, n in counts.items():
    print(name, n)
```

Expected output: `Dr. Bianchi 5` / `Dr. Conti 3`
