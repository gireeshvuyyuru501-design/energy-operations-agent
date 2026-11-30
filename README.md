# Energy Operations Agent

A Google ADK + Gemini portfolio demo using two read-only Python tools and synthetic records.
The first tool looks up an alert by equipment ID. The second retrieves demo guidance by
the alert's condition. The agent cites both records and treats the root cause as unknown.

## Run locally on Windows PowerShell

From the extracted project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item energy_agent\.env.example energy_agent\.env
notepad energy_agent\.env
```

Enter your Google Gemini API key in the local .env file. If your account uses a different
Gemini model, set ENERGY_GEMINI_MODEL to a model that supports function calling.
Then run:

```powershell
.\.venv\Scripts\adk.exe run energy_agent
```

Ask: **Why is Pump P-204 showing high vibration, and what should I check next?**

Expected evidence is ALT-204, 8.1 mm/s against a synthetic threshold of 6.0 mm/s,
and guidance DEMO-SOP-VIB-01. The recommended check is to review the vibration trend
and confirm the reading with maintenance. A root cause remains unconfirmed. For P-999,
the expected outcome is missing evidence.

Offline tests require only Python:

```powershell
python -m unittest discover -s tests -v
```

The tests verify Python tool behavior. The interactive Gemini run requires credentials.
The guidance is fictional and intended for a portfolio demonstration.

## Tools

| Tool | Input | Output |
| --- | --- | --- |
| `lookup_equipment_alert` | Equipment ID | Matching synthetic alert, reading, and threshold |
| `retrieve_maintenance_guidance` | Alert condition | Synthetic guidance and source ID |

Google ADK orchestrates calls to both Python tools. Gemini 3.5 Flash-Lite generates the response using the returned evidence. The tools use exact lookups against in-memory demo records.

## Live demo

| Scenario | Observed result |
| --- | --- |
| P-204 | Alert ALT-204 reported 8.1 mm/s against a 6.0 mm/s demo threshold and cited DEMO-SOP-VIB-01. The root cause remained unconfirmed. |
| P-999 | The agent reported missing evidence for the requested pump. |

![P-204 alert and cited guidance](screenshots/p204-cited-guidance.png)

![P-999 missing evidence](screenshots/p999-missing-evidence.png)

![Offline tool tests](screenshots/offline-tool-tests.png)

The initial model returned a Gemini API 503 during the live run. Both scenarios passed after switching to Gemini 3.5 Flash-Lite.

## License

[MIT](LICENSE)
