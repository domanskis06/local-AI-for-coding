# Student setup guide (do this BEFORE the lab)

**Time needed:** ~15 minutes + download time (~1–3 GB). Please do it **at home**, not in class.
**Lab:** 9 December · "Local generative AI for coding"

## Step 0 – Check your computer

| What | How to check |
|---|---|
| RAM | **Windows:** `Ctrl+Shift+Esc` → Performance → Memory. **macOS:** Apple menu → About This Mac. **Linux:** `free -h` |
| GPU | **Windows:** Task Manager → Performance → GPU. **macOS:** About This Mac (Apple chip = good). |
| Free disk | at least **10 GB** |

## Step 1 – Choose your model

| Your laptop | Model to download |
|---|---|
| < 8 GB RAM or very old | `gemma3:1b` (or `qwen3:1.7b`) |
| 8 GB RAM, no GPU | `llama3.2:3b` (or `gemma4:e2b`) |
| 16 GB RAM / Apple Silicon | `llama3.2:3b` (the lab default) – optionally also `gemma4:e4b` / `phi4-mini` |
| Dedicated GPU / 16 GB+ Mac | `llama3.2:3b` + optional bigger model, e.g. `qwen3:8b` |

> The exact default model will be confirmed by the team before the lab. If in doubt, use `llama3.2:3b`.

## Step 2 – Install Ollama

1. Go to <https://ollama.com/download> and install for your OS (Windows / macOS / Linux).
2. Open a terminal (Windows: *PowerShell*; macOS: *Terminal*) and check: `ollama --version`

## Step 3 – Download the model

```bash
ollama pull llama3.2:3b
```

## Step 4 – Test it

```bash
ollama run llama3.2:3b
```

Inside the chat, once (recommended for coding labs on laptops without a big GPU):

```text
/set parameter num_ctx 8192
```

Then try:

```text
Write a Python function that adds two numbers.
```

You should see an answer appear. It may be slow on weak laptops – that's OK.

**Context tip:** Ollama often defaults to ~4096 tokens on machines without much VRAM (even if the model “supports” 128k). Before each exercise, type `/clear` so old chat history does not eat the window. Keep prompts short; paste only the buggy file, not the solution.

## Step 5 – Get the lab files

Either `git clone https://github.com/domanskis06/local-AI-for-coding.git` or on GitHub click **Code → Download ZIP**.

You will work inside the `code/` folders (each example/exercise has its own folder with `prompt.md`).

## Step 6 – Install Python 3 (for the exercises)

Check with `python --version` (or `python3 --version`). If missing, install from <https://www.python.org/downloads/>.

## Step 7 – Tell us you're ready

Reply in the class chat: **"ready"** or **"problem"** + your RAM/GPU + the error message.

## Troubleshooting

| Problem | Fix |
|---|---|
| `ollama` not recognised | Close and reopen the terminal; reboot if needed |
| Download is very slow / fails | Retry; `ollama pull` resumes. Otherwise ask us for the USB copy |
| Answers extremely slow | Use a smaller model; close browsers/other heavy apps |
| Computer freezes / out of memory | Model too big – use the next smaller one |
| Nothing works | Come to the lab anyway: you'll work in a pair |
