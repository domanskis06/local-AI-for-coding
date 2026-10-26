# Facilitator guide (Szymon & helpers)

Not for students – contains solutions.

## 1. Solutions

### Exercise 1 – `reminder_buggy.py`
Bug: `datetime.strptime(..., "%Y-%d-%m")` – day and month swapped. `2026-12-14` → month 14 → `ValueError`.
Fix: `"%Y-%m-%d"`. Expected first line:
`Hello Marco Rossi, this is a reminder of your appointment with Dr. Bianchi on 14/12/2026 at 09:00.`

**Hint ladder** (give one step at a time):
1. "Read the last line of the error message."
2. "Which part of the date is the program complaining about?"
3. "Compare the format string with `2026-12-14`."

### Exercise 2a – validation
Expected: phone matches digits/`+`/spaces (e.g. regex `^\+?[0-9 ]{7,15}$`), date input has `max` = today (HTML `max` attribute or JS check). Small models often validate only with `required`; push them: *"Also reject a date of birth in the future."*

### Exercise 2b – anonymizer
```python
import csv
with open("appointments.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for i, r in enumerate(rows, 1):
    r["patient_name"] = f"P{i:02d}"
    r["phone"] = ""
with open("appointments_anon.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader(); w.writerows(rows)
```
Discussion: the same patient appearing twice would get two codes – how to fix? (dictionary name → code). Is removing names enough for GDPR? (No – the `reason` column can identify people.)

### Exercise 3 alternatives
- `booking_buggy.py`: key must be `(row["date"], row["time"], row["table"])`. Correct output: only `Laura Marino <-> Franco Bruno`. Currently 3 (false) conflicts.
- `survey_average_buggy.py`: skip empty values. Correct: q1 = 4.20, q2 = 2.00, q3 = 3.80.
- Interview excerpts – expected themes: long queues at 12:30, few vegetarian options, no menu/queue visibility. Persona e.g. "Time-pressed student with lectures at 13:00".

## 2. Quiz questions (with answers)

1. What does an LLM do at each step? → predicts the next token.
2. What does "7B" mean? → 7 billion parameters.
3. Why does quantization matter? → fewer bits per parameter → less RAM, small quality loss.
4. Roughly how much RAM does a 3B 4-bit model need? → ~2–3 GB.
5. Name two advantages of local over cloud. → privacy, cost, offline.
6. Name one disadvantage. → weaker quality, depends on your hardware.
7. What is at `localhost:11434`? → the Ollama server (REST API).
8. The code runs without errors. Is it correct? → not necessarily; test it.
9. What is a hallucination? → confident but invented/wrong answer.
10. Why can't the clinic use ChatGPT for patient data? → health data/GDPR, data would leave the clinic.
11. How can a Python program use the model? → HTTP request to the Ollama API.
12. What can you do if the model's answer is bad? → more context, smaller step, rephrase, different/larger model.

**True/False round (fast):** "A bigger model is always better for your laptop" (F) · "Local models need internet during use" (F) · "The model remembers our chat forever" (F – only within the context window) · "Quantization changes the number of parameters" (F – it changes bits per parameter).

## 3. Ideas to vary the lab
See [extras.md](extras.md#5-running-and-varying-the-exercises). Extra: **"Bug hunt relay"** – groups write a bug in a small script for the next group to fix with the LLM; **"Prompt golf"** – achieve the right output with the shortest prompt; **"Explain it to a child"** – ask the LLM to explain a concept at 3 levels.

## 4. Quality review (before the lab)
Run every exercise prompt **10 times** with the lab model; note the pass rate and common failure modes. Review ≥20 sample answers (also in a second language, e.g. Go or Java for the mini assignment). Add a hint for each frequent failure. Record results in a table:

| Prompt | Model | Runs OK /10 | Typical failure | Hint added |
|---|---|---|---|---|
| | | | | |

## 5. Feedback form (5 questions)
1. Did you get the model running? 2. Which part was most useful? 3. Which part was confusing? 4. Would you use a local LLM again? 5. Pace: too slow / right / too fast?
