# Filled prompt for Exercise 2

Copy everything in the block into Ollama (tested: works with qwen2.5-coder:3b).

```text
Fix this script.
It must: for the first 3 CSV rows, build an English reminder, call Ollama at
http://localhost:11434/api/chat to translate it to Italian, print Italian only.

Observed bugs / errors:
It prints English reminders, never translated. Expected Italian text from Ollama.

Code:
"""Exercise 2: reminder → Ollama translate.  Run: python translate_buggy.py appointments.csv"""
import csv, json, os, sys, urllib.request

URL = "http://localhost:11434/api/chat"
MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5-coder:3b")


def build_reminder(row):
    return (
        f"Hello {row['patient_name']}, reminder with {row['therapist']} "
        f"on {row['appointment_date']} at {row['appointment_time']}."
    )


def to_italian(text):
    msg = "Translate to Italian. Keep names/times. Only the sentence:\n" + text
    data = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": msg}], "stream": False}).encode()
    req = urllib.request.Request(URL, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)["message"]["content"].strip()


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows[:3]:
        print(build_reminder(row))  # Bug: should print to_italian(...)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python translate_buggy.py appointments.csv")
        sys.exit(1)
    main(sys.argv[1])

Corrected full script only. Keep the first-3-rows limit.
```
