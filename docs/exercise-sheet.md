# Exercise sheet – Physiotherapy studio "Dott. Bianchi"

**Story:** A small clinic keeps appointments in a spreadsheet. Patient data is **health data (GDPR)**, so it can't be sent to a cloud AI. The receptionist wastes time phoning patients. You will build small helper tools **with a local LLM**.

**Rules**
1. Use only your local model (`ollama run <model>`). Nothing goes online.
2. Always **run** the code the model gives you. Never trust it blindly.
3. If the answer is wrong: iterate – paste the error, add context, ask again.
4. Raise your card: 🟢 fine · 🟡 need help · 🔴 stuck.
5. Files: `materials/data/` (inputs) and `materials/code/` (starter code).

Tip: tiny models like short, specific prompts. See [`prompt-cheatsheet.md`](prompt-cheatsheet.md).

---

## Exercise 1 – Fix the bug (guided)
```bash
cd materials/code
python reminder_buggy.py ../data/appointments.csv
```
It fails. 
1. Copy the **error message** and the **code** into the LLM and ask what is wrong.
2. Apply the fix and run again.
3. ✅ Done when all 8 reminders print with dates like `14/12/2026`.

*Reflect:* Did the model find it on the first try?

## Exercise 2 – Add a feature (choose 2a or 2b)
**2a – Form validation.** Ask the model for an HTML form for new patients (name, phone, date of birth, reason for visit). Then add validation: valid phone number, date of birth not in the future. Open the file in a browser and test with wrong values.

**2b – Anonymizer.** Write a script that reads `appointments.csv` and writes `appointments_anon.csv` where each `patient_name` becomes `P01`, `P02`, … and the phone number is removed. ✅ Done when the output has no real names.

## Exercise 3 – Open (optional)
Pick one:
- Call the model from your own script (start from `ollama_api_demo.py`): translate each reminder into Italian.
- Fix `booking_buggy.py` or `survey_average_buggy.py`.
- Summarise `interview_excerpts.txt` into 3 main pain points + a persona.
- Run the same prompt on two models and compare.

## Mini assignment
Re-create the **reminder script** in **another language** (Go / Java / JS / C) – or write the anonymizer plus a unit test. 
Write 2–3 sentences: *What did the LLM get wrong, and how did you notice?*
