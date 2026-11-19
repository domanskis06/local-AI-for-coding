# Local Generative AI for Coding: LAB_07

Every student runs an open-weights coding model **on their own laptop** with [Ollama](https://ollama.com).
The model answers on `localhost`, through the CLI or an OpenAI-compatible API.

## Quick start (students)

Do this at home, before the lab. The model is a download of 1–20 GB.

1. Find your row in the **hardware→model table**: [docs/lab-setup.md §1](lab-setup.md#1-pick-your-model).
2. Install Ollama from <https://ollama.com/download> or use provided by us installer (macOS, Windows).
3. Download your model or use provided by us model and check its speed (replace the tag with yours):

   ```sh
   ollama pull qwen2.5-coder:7b
   ollama run qwen2.5-coder:7b --verbose "Write a Python function that reverses a string"
   ```

   `eval rate` is your speed in tokens per second. Under 5 tok/s, take the next row down.

4. Use it from code. The base URL is `http://localhost:11434/v1`, and any API key works:

   ```python
   from openai import OpenAI  # pip install openai

   client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
   reply = client.chat.completions.create(
       model="qwen2.5-coder:7b",
       messages=[{"role": "user", "content": "Explain what a Go slice is"}],
   )
   print(reply.choices[0].message.content)
   ```

Problems: [lab-setup.md §7](lab-setup.md#7-troubleshooting).