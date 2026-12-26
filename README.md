# Local AI Alert Triage Test

Can a locally run security model triage SOC alerts the way I would? I ran
[Foundation-Sec-8B-Reasoning](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning-Q4_K_M-GGUF)
(4-bit) through Ollama on 10 made-up alerts and compared its verdicts with mine.

## Run it
1. Install [Ollama](https://ollama.com) and Python 3.
2. `ollama pull hf.co/fdtn-ai/Foundation-Sec-8B-Reasoning-Q4_K_M-GGUF:Q4_K_M`
3. To make your own calls, edit `my_calls.csv` before looking at `results.csv`.
4. `python triage.py` (this overwrites `results.csv`)

## Results
Run on Windows, CPU only.

| | Escalate | Investigate | Close |
|---|---|---|---|
| Model | 7 | 3 | 0 |
| Me | 2 | 8 | 0 |

- **Agreement:** 3 of 10 (A02, A03, A04)
- **What I learned:** I leaned on Investigate when some alerts, such as external
  invoice forwarding (A05) or an unapproved Domain Admin (A10), justified escalating.
- **Where I question the model:** It escalated the company VPN sign-in (A06) and
  the scheduled vulnerability scan (A09), which look benign once verified.
- **What I would not trust it to do:** Make the final call without an analyst.

## Limits
Small, synthetic alert set; one prompt; one model. Agreement with me is not the
same as accuracy. All data is fictional.

12/25/2026  04:00 PM    <DIR>          .
12/25/2026  02:40 PM    <DIR>          ..
12/25/2026  02:40 PM             1,343 alerts.json
12/25/2026  02:40 PM               216 my_calls.csv
12/25/2026  02:40 PM               926 README.md
12/25/2026  04:00 PM            16,745 results.csv
12/25/2026  02:40 PM             2,027 triage.py
               5 File(s)         21,257 bytes
               2 Dir(s)  364,507,164,672 bytes free
