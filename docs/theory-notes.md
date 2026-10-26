# Theory notes (speaker notes for the grounding part)

Six topics, ~5–6 min each. Each: **key sentence**, explanation, mini-demo/quiz. Always link back to the clinic scenario.

## 1. What is an LLM?
- **Key:** *An autocomplete that has read a huge part of the internet and code.*
- Text → **tokens** (~¾ word each) → predict most likely next token → repeat. Code is regular text, so it works well.
- It doesn't "know"; no internet or file access unless you paste content.
- **Demo:** `The capital of Italy is` → then `def add(a, b):`.
- **Quiz:** If it only predicts the next word, how can it write a program? (Repeats the step thousands of times.)

## 2. Local vs. cloud
| | Cloud | Local (Ollama) |
|---|---|---|
| Privacy | prompts leave your machine | nothing leaves |
| Cost | subscription / per token | free after download |
| Offline | no | yes |
| Quality | best, huge models | good for simple tasks |
| Speed | fast, needs network | depends on hardware |
Link to scenario: patient data → privacy; no budget → cost; bad Wi-Fi → offline. Be honest: local isn't always better.

## 3. Parameters and quantization
- "7B" = 7 billion learned numbers. More = more capable, but heavier and slower.
- Memory ≈ parameters × bytes per parameter (+1–2 GB overhead). 7B at 16-bit ≈ 14 GB; at 4-bit ≈ 3.5 GB (≈5 GB with overhead); 3B at 4-bit ≈ 1.5 GB (≈2–3 GB).
- **Quantization** = fewer bits per number (16 → 8 → 4), like a smaller JPEG: slight quality loss, huge saving.
- **Demo:** `ollama list` (sizes), `ollama ps` (memory in use).
- **Quiz:** Why can an 8 GB laptop run 3B but not 70B?

## 4. Architecture: Ollama is a local server
```
You (terminal / app / VS Code / your program)
        │ HTTP + JSON
        ▼
http://localhost:11434  ← Ollama (REST API)
        ▼
model file → RAM/VRAM → tokens streamed back
```
- `ollama run` is just a client. Any program can call the API; there's an OpenAI-compatible endpoint too.
- Course link: **LLM = a service behind an API**, hosted on localhost.
- **Demo:** the `curl` call from `extras.md`.

## 5. Prompting for code
Prompt = **goal + context + input + constraints + output format.** Give context (code, error, CSV header), iterate, use small steps, ask for explanations.
| Weak | Better |
|---|---|
| "Make a booking script" | "Write a Python 3 script that reads bookings.csv (name, date, time, table) and prints pairs with the same table, date and time. Standard library only. Short comments." |
More patterns: [prompt-cheatsheet.md](prompt-cheatsheet.md).

## 6. Limits: hallucinations
- Confident but wrong answers (invented functions, subtle bugs); small models do it more.
- **Golden rule:** the LLM is a fast junior assistant. *Run it. Test it. Read it.*
- **Demo:** ask about `pandas.read_magic_csv()`.
- **Quiz:** The code runs without errors – is it correct?
