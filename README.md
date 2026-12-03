# SURAKSHA V2 — Gemini Free-tier Beta
Python 3.10+; no dependencies. Extract ZIP and open terminal in folder.

Windows PowerShell:
```powershell
$env:GEMINI_API_KEY = Read-Host "Gemini API key"
$env:GEMINI_MODEL = "gemini-3.1-flash-lite"
python server.py
```
Open http://localhost:8000 and http://localhost:8000/health. Select AI Demo, choose a fictional sample, type any test message and scan. The AI result is about the selected fictional sample, not your typed message. Your typed message is checked locally. Free Google tier may use submitted content for improvement; therefore only fixed fictional samples are sent. Never share keys. The .env.example is documentation; this server reads environment variables directly.

Tests: `python -m unittest discover -s tests -v`.

Render: create a private GitHub repository, upload extracted files excluding secrets, create Docker Web Service, set GEMINI_API_KEY, GEMINI_MODEL, AI_DAILY_LIMIT=10 as environment variables; health check /health. Use HTTPS. Do not enable billing if you require free-only Google usage. Check current quotas in AI Studio. 400/401/403: key or permissions/configuration; 404: model; 429: quota; 503: provider busy. Health confirms configuration only. Daily limit is in-memory per process, resets on restart, not a financial guarantee.

Public beta only: no live URL reputation, screenshot analysis, or production security audit. AI is sample-only, not live customer analysis. Before production add persistent quota controls, robust abuse protection, security and legal/privacy review. Live Gemini and hosting were not tested here.
