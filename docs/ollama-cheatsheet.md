# Ollama cheat sheet

Replace the tag with your model (see [lab-setup.md](lab-setup.md)). Class default: `qwen2.5-coder:3b`.

## Install and check

```shell
brew install ollama                                  # macOS
curl -fsSL https://ollama.com/install.sh | sh        # Linux
irm https://ollama.com/install.ps1 | iex             # Windows (PowerShell)
ollama --version
```

## Models

```shell
ollama pull qwen2.5-coder:3b      # download
ollama list                       # downloaded models
ollama ps                         # loaded now (CPU/GPU)
ollama stop qwen2.5-coder:3b      # unload from memory
ollama rm qwen2.5-coder:3b        # delete from disk
```

## Chat

```shell
ollama run qwen2.5-coder:3b
ollama run qwen2.5-coder:3b --verbose "Write a Python function that reverses a string"   # shows tokens/s
```

Inside the chat:

| Command | Meaning |
|---|---|
| `/clear` | forget the conversation (do this before every new example) |
| `/set parameter num_ctx 8192` | bigger context window (default 4096) |
| `/?` | list commands |
| `/bye` | quit |
| `"""` ... `"""` | multi-line paste |

Scroll long answers: mouse wheel, or `Shift+PageUp` / `Ctrl+Shift+Up`.
Stop a running answer: `Ctrl+C`.

## Server and API (`localhost:11434`)

```shell
ollama serve                                          # only if the app is not running
OLLAMA_CONTEXT_LENGTH=8192 ollama serve               # macOS / Linux
$env:OLLAMA_CONTEXT_LENGTH=8192; ollama serve         # Windows PowerShell
```

macOS / Linux:

```shell
curl http://localhost:11434/api/chat -d '{
  "model": "qwen2.5-coder:3b",
  "stream": false,
  "messages": [{"role": "user", "content": "Say hi in Italian"}]
}'
```

Windows (PowerShell):

```powershell
curl.exe --% http://localhost:11434/api/chat -d "{\"model\":\"qwen2.5-coder:3b\",\"stream\":false,\"messages\":[{\"role\":\"user\",\"content\":\"Say hi in Italian\"}]}"
```

List models over HTTP: `curl http://localhost:11434/api/tags`

## Problems

| Problem | Fix |
|---|---|
| `connection refused` | Ollama is not running: start the app or `ollama serve` |
| `model not found` | `ollama list`, use the exact tag |
| Slow, hot laptop | model too big: `ollama ps`, take a smaller one |
| Answer cut off / ignores code | `/set parameter num_ctx 8192` |
| Strange answer | `/clear` and paste the prompt again; small models are sometimes wrong, run the code |
