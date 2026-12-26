#!/usr/bin/env python3
"""Compare a local model's alert triage with my own calls. Needs only Python 3 and Ollama."""
import csv, json, re, urllib.request

MODEL = "hf.co/fdtn-ai/Foundation-Sec-8B-Reasoning-Q4_K_M-GGUF:Q4_K_M"
URL = "http://localhost:11434/api/chat"
CALLS = ("ESCALATE", "INVESTIGATE", "CLOSE")
PROMPT = ("You are a SOC tier 1 analyst. Triage this alert. Explain briefly, then end with "
          "one line: VERDICT: ESCALATE, VERDICT: INVESTIGATE or VERDICT: CLOSE.\n\nAlert: ")

def ask(alert):
    body = {"model": MODEL, "stream": False, "options": {"temperature": 0, "num_ctx": 4096},
            "messages": [{"role": "user", "content": PROMPT + alert}]}
    req = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.load(r)["message"]["content"]

def verdict(text):
    found = re.findall(r"VERDICT\W*(ESCALATE|INVESTIGATE|CLOSE)", text, re.I)
    return found[-1].upper() if found else "UNCLEAR"

def main():
    with open("my_calls.csv", newline="", encoding="utf-8-sig") as f:
        mine = {r["id"]: r["my_call"].strip().upper() for r in csv.DictReader(f)}
    with open("alerts.json", encoding="utf-8") as f:
        alerts = json.load(f)
    missing = [a["id"] for a in alerts if mine.get(a["id"]) not in CALLS]
    if missing:
        raise SystemExit(f"Fill in my_calls.csv first (ESCALATE/INVESTIGATE/CLOSE): {', '.join(missing)}")
    rows = []
    for a in alerts:
        reply = ask(a["alert"])
        model = verdict(reply)
        rows.append([a["id"], mine[a["id"]], model, mine[a["id"]] == model, reply])
        print(f'{a["id"]}: me={mine[a["id"]]} model={model}')
    with open("results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "my_call", "model_call", "agree", "model_reply"])
        w.writerows(rows)
    print(f"Agreement: {sum(r[3] for r in rows)}/{len(rows)}")

if __name__ == "__main__":
    main()
