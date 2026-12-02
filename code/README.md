# Lab code

Each lesson folder: starting point (`*_buggy.*` / source), `prompt.md` (prompt to paste into Ollama) and data.

| Folder | Role |
|---|---|
| `example-01-gdpr-clinic/` | Example 1 - GDPR, patient data, fix a script |
| `example-02-classified-code/` | Example 2 - classified clinic code (Go), explain it |
| `example-03-offline-clinic/` | Example 3 - clinic offline, SOAP -> JSON |
| `exercise-01-anonymize/` | Exercise 1 |
| `exercise-02-compose-translate/` | Exercise 2 |
| `final-assignment/` | Final assignment + screenshot |
| `solutions/` | Fallbacks: working solution files and, for exercises, `prompt_filled.md` (prompt with TODOs filled, tested) |

Run a solution from the lesson folder, e.g.:

```
cd ./exercise-01-anonymize
python ../solutions/exercise-01-anonymize/anonymize_solution.py appointments.csv out.csv
```
