# Local Generative AI for Coding

**Service Design and Engineering 2026 · University of Trento · Lab · 2 hours · ~30 students on their own laptops**

Students run an open-weights coding model **on their own laptop** with [Ollama](https://ollama.com) and use it as a free, private coding assistant. Nothing leaves the machine: no subscription, no cloud. Ollama is a local web service (REST API on `http://localhost:11434`), so every laptop is its own service.

Class default model: `qwen2.5-coder:3b` (smaller or bigger model depending on the laptop, see [lab-setup](docs/lab-setup.md)).

## Lab content

| Part | Folder | Idea |
|---|---|---|
| Example 1 | `code/example-01-gdpr-clinic/` | Patient data (GDPR) cannot go to the cloud: fix a script with a local LLM |
| Example 2 | `code/example-02-classified-code/` | Classified clinic payment code (Go): ask the LLM to explain it |
| Example 3 | `code/example-03-offline-clinic/` | Clinic Wi-Fi is down: convert a SOAP/XML response to REST-style JSON |
| Exercise 1 | `code/exercise-01-anonymize/` | Fix an anonymizer script |
| Exercise 2 | `code/exercise-02-compose-translate/` | Compose a local script with the Ollama HTTP service |
| Final assignment | `code/final-assignment/` | Screenshot of Ollama output |

Each code folder: `*_buggy.*` (starting point), `*_solution.*` (fallback if the model fails), `prompt.md` (ready-to-paste prompt), data files.

## Docs

- [`docs/description.md`](docs/description.md) - short description of the lab
- [`docs/lab-setup.md`](docs/lab-setup.md) - install Ollama and pick a model (do it before the lab)
- [`docs/ollama-cheatsheet.md`](docs/ollama-cheatsheet.md) - handy Ollama commands
