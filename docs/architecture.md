# System Architecture

## Goals

Rakshak AI protects Indian users from phishing links, scam SMS, malicious APKs, fake UPI requests, courier scams, KYC scams, investment scams, and impersonation. The architecture prioritizes user consent, privacy, sandbox isolation, explainability, multilingual warnings, and human approval for cybercrime reporting.

## Components

```mermaid
sequenceDiagram
  participant App as Mobile App
  participant API as FastAPI Gateway
  participant A1 as Agent 1 Sandbox
  participant A2 as Agent 2 Detection
  participant A3 as Agent 3 Language
  participant A4 as Agent 4 Reporting
  participant DB as PostgreSQL
  participant SB as Sandbox Service

  App->>API: POST /v1/analyze
  API->>A1: isolate link
  A1->>SB: sandbox URL visit
  SB-->>A1: telemetry
  A1->>A2: telemetry + message
  A2->>A2: reputation + ML + rules
  A2->>A3: risk result + region
  A3-->>API: localized warning
  A2->>A4: if score above threshold
  A4-->>API: draft report
  API->>DB: persist analysis
  API-->>App: full result
```

## Agent Contracts

Each agent receives typed input and returns typed output. Agents communicate through the orchestrator, not directly through ad hoc service calls.

### Agent 1 Output

```json
{
  "final_url": "https://example.test/login",
  "redirect_chain": ["https://bit.ly/example", "https://example.test/login"],
  "screenshot": "evidence://analysis-id/page.png",
  "detected_downloads": [],
  "dns_requests": ["example.test"],
  "page_metadata": {"title": "Bank Login"},
  "javascript_events": ["location_replace"],
  "behavior_score": 7.5
}
```

### Agent 2 Output

```json
{
  "is_scam": true,
  "scam_type": "UPI Scam",
  "confidence": 94,
  "risk_score": 8.7,
  "risk_level": "High",
  "explanation": "This page impersonates a banking login and asks for sensitive payment details."
}
```

### Agent 3 Output

```json
{
  "language": "hi",
  "warning_text": "Yeh link dhokhadhadi wala ho sakta hai...",
  "tts_enabled": true,
  "accessibility_mode": true
}
```

### Agent 4 Output

```json
{
  "report_required": true,
  "pdf_path": "reports/analysis-id.pdf",
  "json_report": {},
  "email_subject": "Urgent Cyber Scam Report - Phishing Attempt Detected",
  "email_body": "An AI cybersecurity system detected..."
}
```

## Deployment

The backend is Kubernetes-ready. Production deployments should run the sandbox service with a hardened container runtime, egress controls, read-only filesystems, seccomp/AppArmor profiles, and short-lived evidence storage credentials.
