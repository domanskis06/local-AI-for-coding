"""Example 2: day filter + Ollama briefing.  Run: python digest_buggy.py appointments.csv"""
import csv, json, os, sys, urllib.request

URL = "http://localhost:11434/api/chat"
MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2:3b")


def bullets(rows):
    return "\n".join(
        f"- {r['appointment_time']} {r['patient_name']} with {r['therapist']} ({r['reason']})"
        for r in rows if r["appointment_date"] == "2026-12-14"
    )


def italian_briefing(text):
    msg = "Short Italian briefing (3-5 sentences). Keep names/times. Italian only.\n\n" + text
    data = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": msg}], "stream": False}).encode()
    req = urllib.request.Request(URL, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)["message"]["content"].strip()


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        text = bullets(list(csv.DictReader(f)))
    print(text)  # Bug: should call italian_briefing(text)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python digest_buggy.py appointments.csv")
        sys.exit(1)
    main(sys.argv[1])
