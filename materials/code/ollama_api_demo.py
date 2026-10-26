"""Guided example 3: talk to the local Ollama server from your own code.

Needs only the Python standard library.
Run:  python ollama_api_demo.py "Explain what a CSV file is in one sentence."
Optional: set OLLAMA_MODEL (default: llama3.2:3b), e.g.  $env:OLLAMA_MODEL="gemma3:1b"
"""
import json
import os
import sys
import urllib.request

URL = "http://localhost:11434/api/chat"  # Ollama's native chat endpoint
MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2:3b")


def ask(prompt: str) -> str:
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,  # one JSON answer instead of a token stream
    }
    req = urllib.request.Request(
        URL, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)["message"]["content"]


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Say hello in Italian."
    print(ask(question))
