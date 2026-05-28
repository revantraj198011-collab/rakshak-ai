# Rakshak AI API

FastAPI service for scam analysis, agent orchestration, persistence, analytics, and report approval.

## Run Locally

```bash
pip install -r services/api/requirements.txt
PYTHONPATH=services/api uvicorn app.main:app --reload
```

## Test

```bash
PYTHONPATH=services/api pytest services/api/tests
```

## Notes

- `/v1/analyze` requires `user_consent=true`.
- The report approval API records approval intent but does not auto-submit complaints.
