# Prompt cheat sheet for coding with a local LLM

## Formula
**Goal + Context + Input + Constraints + Output format**

## Templates

| Task | Template |
|---|---|
| Write code | `Write a <language> script that <goal>. Input: <format/columns>. Output: <format>. Use only the standard library. Add short comments.` |
| Explain code | `I don't know <language>. Explain this code line by line in simple English, then summarise in 2 sentences: <code>` |
| Fix a bug | `This code <what should happen> but <what happens>. Error: <paste error>. Code: <paste code>. Explain the cause and give the fixed code.` |
| Add a feature | `Here is working code: <code>. Add <feature>. Don't change anything else. Show only the modified parts.` |
| Write tests | `Write unit tests for this function using <framework>. Include edge cases: empty input, invalid values.` |
| Review | `Review this code. List up to 5 possible bugs or improvements, most important first.` |
| Convert language | `Rewrite this Python code in <Go/Java/JS>, keeping the same behaviour. Explain differences.` |
| Summarise | `Summarise these notes into 3 bullet points of main problems: <text>` |

## Good habits
- **Small steps.** One task per prompt, especially with 1–4B models.
- **Paste real context** (error messages, CSV header, a sample row).
- **State constraints** (language version, no external libraries).
- **Iterate:** "shorter", "add comments", "that failed with: …".
- **Run it.** Always. Check with a tiny test input where you know the right answer.
- **Fresh chat** when the model gets confused (`/clear` in `ollama run`).

## Useful `ollama run` commands
`/bye` exit · `/clear` clear context · `/set parameter temperature 0` more deterministic · `/show info` model details
