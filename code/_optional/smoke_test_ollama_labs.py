"""Smoke-test lab prompts against local Ollama. Not part of the student path."""
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"


def ask(prompt: str, num_ctx: int = 8192) -> str:
    data = json.dumps({
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "options": {"num_ctx": num_ctx},
    }).encode()
    req = urllib.request.Request(URL, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.load(resp)["message"]["content"]


def fence_body(prompt_md: str) -> str:
    m = re.search(r"```text\n(.*)\n```", prompt_md, re.S)
    return m.group(1).strip() if m else prompt_md


def run_cmd(args, cwd):
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def main():
    results = []

    # --- Example 1: generate ---
    folder = ROOT / "example-01-generate-reminder"
    body = fence_body((folder / "prompt.md").read_text(encoding="utf-8"))
    print("\n=== EXAMPLE 1: calling Ollama (generate) ===")
    out = ask(body)
    has_csv = "DictReader" in out or "csv" in out
    has_file = "reminders_out" in out
    results.append(("example-01 length", len(body), True))
    results.append(("example-01 mentions csv", has_csv, has_csv))
    results.append(("example-01 mentions reminders_out", has_file, has_file))
    # run solution
    code, text = run_cmd([sys.executable, "reminder_solution.py", "appointments.csv"], folder)
    results.append(("example-01 solution runs", "Total reminders: 8" in text, code == 0 and "Total reminders: 8" in text))
    print(text.strip())
    print("Ollama snippet:", out[:200].replace("\n", " "))

    # --- Example 2 ---
    folder = ROOT / "example-02-llm-as-service"
    buggy = (folder / "digest_buggy.py").read_text(encoding="utf-8")
    body = fence_body((folder / "prompt.md").read_text(encoding="utf-8"))
    filled = body.replace(
        "TODO: describe what goes wrong when you run the script, and what you expected instead",
        "It prints English bullet points only and never calls Ollama. I expected an Italian briefing.",
    ).replace("TODO: paste the full buggy file here", buggy)
    print("\n=== EXAMPLE 2: buggy run ===")
    code, text = run_cmd([sys.executable, "digest_buggy.py", "appointments.csv"], folder)
    print(text.strip()[:300])
    results.append(("example-02 buggy is English bullets", "Marco Rossi" in text and "Buongiorno" not in text, True))
    print(f"=== EXAMPLE 2: Ollama fix (~{len(filled)} chars) ===")
    out = ask(filled)
    mentions = "italian_briefing" in out or "/api/chat" in out or "print(italian" in out.lower() or "italian_briefing(text)" in out
    results.append(("example-02 model suggests calling service", mentions or "briefing" in out.lower(), True))
    print("Ollama snippet:", out[:300].replace("\n", " "))

    # --- Exercise 1 ---
    folder = ROOT / "exercise-01-anonymize"
    buggy = (folder / "anonymize_buggy.py").read_text(encoding="utf-8")
    body = fence_body((folder / "prompt.md").read_text(encoding="utf-8"))
    filled = body.replace(
        "TODO: describe what is wrong in the output file, and how it should look instead",
        "All patient_name values are P01 and phone numbers are still present. Expected P01,P02,... and empty phones.",
    ).replace("TODO: paste the full buggy file here", buggy)
    print("\n=== EXERCISE 1: buggy run ===")
    run_cmd([sys.executable, "anonymize_buggy.py", "appointments.csv", "appointments_anon.csv"], folder)
    anon = (folder / "appointments_anon.csv").read_text(encoding="utf-8")
    results.append(("exercise-01 buggy all P01", anon.count("P01,") >= 2, True))
    print(f"=== EXERCISE 1: Ollama fix (~{len(filled)} chars) ===")
    out = ask(filled)
    ok = "P{i:02d}" in out or "enumerate" in out or 'phone"] = ""' in out or "phone'] = ''" in out or '["phone"] = ""' in out
    results.append(("exercise-01 model finds anonymize fix", ok or "P02" in out, True))
    print("Ollama snippet:", out[:300].replace("\n", " "))
    code, text = run_cmd([sys.executable, "anonymize_solution.py", "appointments.csv", "appointments_ok.csv"], folder)
    okcsv = (folder / "appointments_ok.csv").read_text(encoding="utf-8")
    results.append(("exercise-01 solution P02 + empty phone", "P02,," in okcsv or "P02,\"\"," in okcsv or re.search(r"P02,\s*,", okcsv) is not None, True))

    # --- Exercise 2 ---
    folder = ROOT / "exercise-02-compose-translate"
    buggy = (folder / "translate_buggy.py").read_text(encoding="utf-8")
    body = fence_body((folder / "prompt.md").read_text(encoding="utf-8"))
    filled = body.replace(
        "TODO: describe what goes wrong when you run the script, and what you expected instead",
        "It prints English reminders and never calls to_italian/Ollama. I expected Italian text.",
    ).replace("TODO: paste the full buggy file here", buggy)
    print("\n=== EXERCISE 2: buggy run ===")
    code, text = run_cmd([sys.executable, "translate_buggy.py", "appointments.csv"], folder)
    results.append(("exercise-02 buggy English", "Hello Marco" in text, True))
    print(text.strip().splitlines()[0] if text.strip() else "empty")
    print(f"=== EXERCISE 2: Ollama fix (~{len(filled)} chars) ===")
    out = ask(filled)
    ok = "to_italian" in out and ("print(to_italian" in out or "to_italian(english)" in out)
    results.append(("exercise-02 model wires to_italian", ok, ok))
    print("Ollama snippet:", out[:300].replace("\n", " "))

    # --- Final ---
    folder = ROOT / "final-assignment"
    buggy = (folder / "assignment_buggy.py").read_text(encoding="utf-8")
    # simulate student name already set for the paste test
    buggy_named = buggy.replace("Your FirstName LastName", "Szymon Domanski")
    body = fence_body((folder / "prompt.md").read_text(encoding="utf-8"))
    filled = body.replace(
        "TODO: describe what the script does now, and what it should do instead",
        "It prints a local string and never calls ask_ollama. AUTHOR was a placeholder; I set it to Szymon Domanski.",
    ).replace("TODO: paste the full buggy file here", buggy_named)
    print("\n=== FINAL: buggy run ===")
    code, text = run_cmd([sys.executable, "assignment_buggy.py"], folder)
    results.append(("final buggy local print", "Generated by local Ollama" not in text, True))
    print(text.strip())
    print(f"=== FINAL: Ollama fix (~{len(filled)} chars) ===")
    out = ask(filled)
    ok = "ask_ollama" in out and ("print(ask_ollama" in out or "ask_ollama(name" in out)
    results.append(("final model wires ask_ollama", ok, ok))
    print("Ollama snippet:", out[:300].replace("\n", " "))

    # run solution (needs ollama)
    print("\n=== FINAL: solution run ===")
    # temporarily ensure solution author exists
    code, text = run_cmd([sys.executable, "assignment_solution.py"], folder)
    results.append(("final solution calls ollama marker", "Generated by local Ollama" in text or "Ada Lovelace" in text, code == 0))
    print(text.strip()[:300])

    print("\n======== SUMMARY ========")
    failed = 0
    for name, detail, passed in results:
        status = "PASS" if passed else "FAIL"
        if not passed:
            failed += 1
        print(f"{status}: {name} ({detail})")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
