# Agent Communication Pipeline

```mermaid
flowchart TD
  Input["Message Input\nSMS / Notification / Manual / QR"]
  Consent["Consent Gate"]
  Agent1["Agent 1\nSandbox Link Isolation"]
  Agent2["Agent 2\nScam Detection"]
  Agent3["Agent 3\nRegional Response"]
  Agent4["Agent 4\nGovernment Reporting"]
  Store["PostgreSQL + Evidence Store"]
  Output["Mobile Alert + Report Draft"]

  Input --> Consent
  Consent --> Agent1
  Agent1 --> Agent2
  Agent2 --> Agent3
  Agent2 --> Agent4
  Agent1 --> Store
  Agent2 --> Store
  Agent4 --> Store
  Agent3 --> Output
  Agent4 --> Output
```

## Pipeline Rules

- Agent 1 handles isolation and telemetry only.
- Agent 2 owns final risk scoring.
- Agent 3 owns human-readable warnings and TTS language selection.
- Agent 4 owns report generation and approval state.
- No agent auto-submits reports.
- All website content is treated as untrusted data.
