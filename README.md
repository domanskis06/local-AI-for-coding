# Local Generative AI for Coding

**Service Design and Engineering 2026 · University of Trento · Lab: 9 December 2026 · 2 hours · up to ~30 students on their own laptops**

Students install an LLM **on their own laptop** (via Ollama), use it as a free, private coding assistant, and learn what it can and cannot do. No subscriptions, no cloud, no code leaving the machine.

**Core idea – "every laptop is the service":** Ollama is a local server with a REST API at `http://localhost:11434`, so the "available through an API" requirement holds on every machine, and students also call it from code.

**Decisions so far:** local only (no cloud) · no usage limits · small models per hardware tier · lab = theory → guided examples → exercises → mini assignment.

**More files:** [theory notes](docs/theory-notes.md) · [setup guide](docs/student-setup-guide.md) · [exercise sheet](docs/exercise-sheet.md) · [facilitator guide](docs/facilitator-guide.md) · [prompt cheat sheet](docs/prompt-cheatsheet.md) · [lab-day runbook](docs/lab-day-runbook.md) · [resources](docs/resources.md) · [extras (risks, timeline, glossary, variations)](docs/extras.md) · [optional API gateway](docs/optional-api-gateway.md) · [data](materials/data) · [code](materials/code)

---

## 1. Roles (proposal)

| Person | Role |
|---|---|
| **Giulia** | Slides, presents the theory, answers questions |
| **Slava** | Environment & models: setup guide, benchmark of models on real laptops, offline model pack |
| **Jan** | Distribution & fallback: test install on Win/macOS/Linux, USB/offline fallback, optional API gateway |
| **Szymon** | Exercises, handout, quiz questions, solutions; reviews model answer quality |
| **Afomia** | QA + timekeeper + resources list, dry runs, feedback form, helper in class |

## 2. Technology stack

| Layer | Choice |
|---|---|
| LLM runtime | **Ollama** (Win/macOS/Linux installer, built-in REST API) |
| Interface | terminal `ollama run`, Ollama desktop app; optional VS Code + Continue/Cline |
| Exercise language | **Python 3** (main), Go for one example, free choice for the mini assignment |
| API | Ollama `/api/chat` and OpenAI-compatible `/v1/chat/completions` |
| Distribution | native install (no Docker/VM for students); repo clone/ZIP; USB fallback |

## 3. Hardware and models

Needs: ≥10 GB free disk (SSD), Windows 10/11 / macOS 12+ / Linux. Internet only for the pre-lab download.

| Student laptop | Model (Ollama tag) | Experience |
|---|---|---|
| < 8 GB RAM / very old | `gemma3:1b` or `qwen3:1.7b` | work in pairs if needed |
| 8 GB RAM, no GPU | `gemma4:e2b` or `llama3.2:3b` | slow, fine for simple tests |
| 16 GB RAM / Apple Silicon | `gemma4:e4b` or `phi4-mini` | decent to very good |
| NVIDIA GPU 6–8 GB VRAM | 7–8B (e.g. `qwen3:8b`) | fast |
| GPU 12 GB+ / Mac 16 GB+ | 14B and above | excellent |

| Model | Size (Q4) | Strength |
|---|---|---|
| Gemma 4 E2B / E4B | ~2 / ~3 GB (estimate) | newest, sensible default |
| Phi-4 Mini (3.8B) | ~2.7 GB | best reasoning under 4B |
| Llama 3.2 3B | ~2.2 GB | well-tested all-rounder |
| Qwen 3 1.7B | ~1.1 GB | multilingual (Italian) |
| Gemma 3 1B | ~720 MB | smallest usable |

**Proposal:** one shared 3–4B model (`llama3.2:3b`) so everyone does the same exercises; stronger laptops may also try 7–8B. Slava verifies tags/sizes (marked "estimate") and tests one coder model (e.g. `qwen2.5-coder`).

## 4. Lab timeline (120 min)

| Time | Min | Block | Who |
|---|---|---|---|
| 0:00 | 5 | **Hook scenario** (clinic: reminders, patient data can't leave) + question | Giulia |
| 0:05 | 10 | **Setup check** (`ollama run <model> "hello"`), pair weak laptops | all |
| 0:15 | 35 | **Theory** (6 topics, see §5) with mini-demos | Giulia |
| 0:50 | 15 | **Guided examples** (3 live demos) | Szymon |
| 1:05 | 5 | Break / catch-up | – |
| 1:10 | 25 | **Exercises 1–3** (simple → open, guided → own) | Szymon + all |
| 1:35 | 15 | **Mini assignment** (same task + twist) | all |
| 1:50 | 10 | **Wrap-up**: takeaways, quiz, feedback, Q&A | Giulia |

Must fit in 2 h *including* helping people. Cut if late: Exercise 3, shrink mini assignment to homework. Draft notes said 40 or 50 min theory; we propose 35 + 15 min examples.

## 5. Grounding theory (details: [theory-notes.md](docs/theory-notes.md))

1. **What is an LLM?** A program that learned from huge amounts of text and code which token (word piece) is likely to come next, and generates answers by predicting one token at a time. It does not truly "understand" and sees only what you paste into it.
2. **Local vs. cloud.** Cloud AI is more powerful but sends your data to someone else's servers and costs money; a local model is private, free and offline, but smaller and weaker. For the clinic: patient data needs privacy, there is no budget, and the Wi-Fi is bad.
3. **Model size and quantization.** "7B" means 7 billion learned numbers: more means better answers but more memory (a 7B model at full 16-bit precision needs ~14 GB). Quantization stores each number with fewer bits (e.g. 4), like a smaller JPEG, so the model shrinks to ~4 GB with little quality loss and fits a laptop.
4. **How Ollama works.** Ollama is a small server running on your computer at `http://localhost:11434`; the terminal chat is just one client, and any program (Python, VS Code, curl) can call it over HTTP. So the model is a *service behind an API*, hosted on your own laptop.
5. **Prompting for code.** A good prompt states the goal, the context (code, error message, file format), the constraints and the desired output, and asks for one small task at a time. If the answer is wrong, add information and iterate.
6. **Limits and verification.** Models give confident but wrong answers (invented functions, subtle bugs), small ones more often, and code that runs can still be incorrect. Always *run it, test it, read it*.

## 6. Slide skeleton (~18 slides, one idea each, minimal text)

| # | Slide | Content |
|---|---|---|
| 1 | Title | topic, names, date |
| 2 | Agenda | 5 blocks of the lab |
| 3 | Scenario | physio clinic, GDPR, no budget – "which AI would you use?" |
| 4 | You will… | install · code with it · call it from a program · judge it |
| 5–6 | What is an LLM? | autocomplete analogy; tokens → next token → repeat |
| 7 | Poll | "How can it write a whole program?" |
| 8–9 | Local vs cloud | 4-row table; back to the scenario |
| 10–11 | Parameters, quantization | "7B"; JPEG analogy 16→4 bit |
| 12 | Will it fit? | memory formula + hardware table |
| 13 | Architecture | client → localhost:11434 → model |
| 14 | Prompting | weak vs better prompt |
| 15 | Limits | hallucination + "Run it. Test it. Read it." |
| 16 | Live demo | 3 guided examples (prompts on a recap slide) |
| 17 | Exercises + mini assignment | where to find the handout, rules |
| 18 | Wrap-up & links | 3 takeaways, QR to repo/resources, feedback form |

## 7. Scenario, examples, exercises

**Main scenario:** *Physiotherapy studio "Dott. Bianchi"* – health data (GDPR) can't go to the cloud, receptionist phones patients manually. Alternatives (Trattoria, PhD researcher Magda) are in [extras](docs/extras.md#4-all-three-scenarios).

**Guided examples (15 min)**

1. **Explain Go code I can't read** – paste [`explain_me.go`](materials/code/explain_me.go): *"I don't know Go. Explain line by line, then summarise in 2 sentences."*
2. **Write a script from a clear description** – reminders from [`appointments.csv`](materials/data/appointments.csv) (vague vs detailed prompt; **run** the result).
3. **Call the model from code** – `curl` + [`ollama_api_demo.py`](materials/code/ollama_api_demo.py).
4. *(optional)* **Hallucination** – ask about `pandas.read_magic_csv()`.

**Exercises (25 min)** – handout: [exercise-sheet.md](docs/exercise-sheet.md), solutions: [facilitator-guide.md](docs/facilitator-guide.md)

1. **Guided – fix the bug:** [`reminder_buggy.py`](materials/code/reminder_buggy.py) crashes (day/month swapped). Paste error + code into the LLM, fix, verify.
2. **Semi-guided – add a feature:** (a) validation on a patient HTML form (phone, birth date not in future) or (b) anonymize names in the CSV (`P01`, `P02`…).
3. **Open (optional):** call the API from your own script (translate reminders to Italian) · fix another buggy script · summarise interview excerpts · compare two models.

**Ways to run them:** pairs, prompt battle, spot-the-bug-in-AI-output, model showdown, traffic-light cards, live poll – see [extras](docs/extras.md#5-running-and-varying-the-exercises).

**Mini assignment:** same task + a twist – e.g. re-do the reminder script in **Go/Java/JS/C**, or the anonymizer **with a unit test**. Deliverable: working program + 2–3 sentences: *what did the LLM get wrong and how did you notice?*

## 8. Key risks (full table in [extras](docs/extras.md#6-risks-and-mitigations))

Weak laptops → small models + pairs · nothing installed → pre-lab homework + USB · slow Wi-Fi → download at home · wrong model answers → pre-test every prompt, review ≥20 answers · timing → timekeeper, cuttable blocks.

## 9. Questions for the mentor

1. Is 35 min theory + 15 min examples a good balance?
2. OK to ask classmates to install software and download ~2 GB beforehand?
3. One scenario with alternative tracks, or all three?

## 10. Mentor checklist → where

| Checklist item | Section |
|---|---|
| Detailed outline + timeline | §4 |
| Slide skeleton | §6 |
| Examples/exercise sketches | §7 |
| Grounding theory | §5 |
| Educational material | [resources](docs/resources.md) |
| Technologies / environment / roles | §2, §3, §1 |
