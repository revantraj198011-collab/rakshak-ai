# Rakshak AI

Intelligent Scam Detection and Reporting System for Indian mobile users.

Rakshak AI is a production-grade reference implementation for detecting phishing, scam SMS, suspicious WhatsApp notification links, fake payment requests, malicious APK URLs, and impersonation attacks. It uses a four-agent AI orchestration pipeline, a Dockerized browser sandbox, URL reputation checks, a phishing classifier, multilingual warnings, and user-approved cybercrime report generation.

## Architecture

```mermaid
flowchart LR
  Mobile["Android/iOS App\nReact Native"]
  API["FastAPI Gateway\nConsent + Rate Limits"]
  Orchestrator["LangGraph-style\nAgent Orchestrator"]
  Sandbox["Sandbox Service\nDocker + Chromium"]
  VT["VirusTotal API"]
  ML["Phishing ML Classifier"]
  DB[("PostgreSQL")]
  Storage["Encrypted Evidence Store"]
  Reports["PDF/JSON/Email Reports"]

  Mobile --> API
  API --> Orchestrator
  Orchestrator --> Sandbox
  Orchestrator --> VT
  Orchestrator --> ML
  Orchestrator --> DB
  Sandbox --> Storage
  Orchestrator --> Reports
```

## Four-Agent Flow

1. **Sandbox Link Isolation Agent**
   Opens suspicious links in an isolated Chromium container, records redirects, screenshots, metadata, downloads, and behavior telemetry.

2. **Scam & Phishing Detection Agent**
   Combines sandbox telemetry, URL reputation, Indian banking domain checks, homoglyph detection, urgency-pattern analysis, and a lightweight ML classifier.

3. **Regional Language Response Agent**
   Generates simple, localized warnings in Indian languages, returns text-to-speech payload metadata, and supports accessibility mode.

4. **Government Reporting Agent**
   Prepares user-approved reports for Indian cybercrime reporting workflows. It never auto-submits complaints.

## Repository Layout

```text
apps/mobile/                 React Native mobile app skeleton
services/api/                FastAPI backend and agent orchestration
services/sandbox/            Dockerized Chromium sandbox service
services/ml/                 Phishing classifier training/inference code
infra/k8s/                   Kubernetes manifests
infra/docker-compose.yml     Local development stack
docs/                        Architecture, API, security, threat model
templates/reports/           Government complaint templates
data/samples/                Safe sample scam datasets
.github/workflows/           CI pipeline
```

## Local Development

```bash
docker compose -f infra/docker-compose.yml up --build
```

API docs are available at `http://localhost:8000/docs`.

## MVP Demo Flow

1. Start the stack with Docker Compose.
2. Open the mobile app and accept consent-first monitoring.
3. Paste a suspicious SMS, WhatsApp notification text, UPI link, or APK link.
4. Review the risk score, regional warning, detected indicators, and report draft approval.

## Safety and Legal Boundaries

- WhatsApp content is only analyzed from notification listener payloads or user-shared text.
- SMS and notification monitoring require explicit consent.
- Suspicious links are never opened in the device browser.
- Government reports are generated for review and require user approval before submission.
- Evidence is encrypted at rest and minimized to the data needed for user protection and reporting.

## Status

This MVP includes core APIs, consent-first scanning, orchestration flow, sandbox contract, mobile screens, database persistence, dashboard analytics, report approval, deployment manifests, tests, templates, and security documentation. Real-world deployment must still add platform entitlements, compliance review, security testing, and app-store policy review.
