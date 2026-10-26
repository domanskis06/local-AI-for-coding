# Extras (moved out of the README)

## 1. Ollama cheat sheet
```bash
ollama pull llama3.2:3b     # download (once)
ollama run  llama3.2:3b     # chat (/bye to exit)
ollama list                 # installed models
ollama ps                   # loaded models + memory
ollama rm   llama3.2:3b     # delete
```
```bash
curl http://localhost:11434/api/chat -d '{"model":"llama3.2:3b","messages":[{"role":"user","content":"Write a Python function that reverses a string."}],"stream":false}'
curl http://localhost:11434/v1/chat/completions -H "Content-Type: application/json" -d '{"model":"llama3.2:3b","messages":[{"role":"user","content":"Hello!"}]}'
```

## 2. Decisions from the draft mentor session
Only local (no cloud) · local LLMs have no usage limits · lab on 9 December · table of small models per hardware tier · lab shape: idea+theory → guided examples → 2–3 exercises → mini assignment · exercises simple→sophisticated, guided→own idea. The original cloud/Go-gateway idea is kept as a stretch goal: [optional-api-gateway.md](optional-api-gateway.md).

## 3. Rule of thumb for memory
`RAM ≈ parameters × bytes per parameter + 1–2 GB`. 7B@16-bit = 14 GB · 7B@4-bit ≈ 3.5 GB (+overhead ≈ 5 GB) · 3B@4-bit ≈ 1.5 GB (+overhead ≈ 2–3 GB).

## 4. All three scenarios
| Scenario | Demo 1 | Demo 2 | Exercises |
|---|---|---|---|
| **Trattoria da Nonna Rosa** | HTML page for a menu | Python: sort bookings by time, flag double bookings | 1) gluten-free/vegetarian filter 2) fix `booking_buggy.py` 3) (opt.) summarise 10 reviews |
| **Physio "Dott. Bianchi"** (main) | Python reminders from CSV | HTML form for new patients | 1) fix `reminder_buggy.py` 2) validation / anonymizer 3) (opt.) open task |
| **PhD researcher Magda** | Python averages from survey CSV | HTML table of results | 1) pseudonymise transcripts (P01…) 2) fix `survey_average_buggy.py` 3) (opt.) summarise excerpts + persona |

## 5. Running and varying the exercises
| Format | How |
|---|---|
| Pairs (pilot + navigator) | One prompts, one reviews; swap each exercise |
| Prompt battle | Same task, compare whose prompt needs fewer iterations |
| Spot the bug in AI output | Give a pre-generated wrong answer |
| Model showdown | 1B vs 3–4B on the same prompt |
| Traffic-light cards | green / yellow / red so 5 helpers can prioritise |
| Live poll | Kahoot/Mentimeter between theory topics |
| Student demo | 1–2 volunteers show a solution |

Easier: copy-paste prompt, smaller task, pairs, Trattoria. Harder: only the goal given, constraints (no libraries, unit tests), another language, "write tests first", paste output back for a code review.
Fast finishers: compare two models; OpenAI Python client with `base_url="http://localhost:11434/v1"`; LLM reviews its own code; VS Code + Continue/Cline.

## 6. Risks and mitigations
| Risk | Mitigation |
|---|---|
| Laptop too weak | smallest models, pairs, spare laptops |
| Nothing installed beforehand | pre-lab homework + "ready" check, USB with installers/models |
| 30 people downloading on Wi-Fi | download at home; USB copy of `~/.ollama/models` |
| Model too slow | ≤4B model, short prompts, close apps, check `ollama ps` |
| Wrong/unstable answers | pre-test every prompt, review ≥20 answers, add hints; tell students outputs vary |
| Timing slips | timekeeper, cut Ex. 3, mini assignment as homework |
| Installer blocked | pair up |
| Privacy | all local, fake data only |

## 7. Preparation timeline (proposal)
| By | Milestone |
|---|---|
| Mentoring session | present README; confirm roles |
| +1 week | slides MVP; exercises tested; setup guide tested on Win/Mac/Linux |
| +2 weeks | model benchmark; 20 sample answers reviewed; final model |
| ~19–22 Nov | dry run #1 (stopwatch) |
| ~26–28 Nov | finalise slides/handout; send setup guide |
| ~2 Dec | dry run #2 with classmates; collect "ready" replies |
| ~7 Dec | freeze; USB sticks; runbook checked |
| **9 Dec** | lab |

## 8. Glossary
**LLM** model predicting the next token · **Token** word piece · **Parameter** learned number ("7B" = 7 billion) · **Open-weights** public model file · **Quantization** fewer bits per number · **Inference** running a trained model · **Context window** text the model sees at once · **Hallucination** confident wrong answer · **Ollama** local LLM runner with REST API at `localhost:11434` · **VRAM** GPU memory · **Streaming** answer token by token · **GDPR** EU data-protection law.
