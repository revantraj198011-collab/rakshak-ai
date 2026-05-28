# Threat Model

## Assets

- User phone number and authentication state.
- SMS and notification snippets shared for analysis.
- Suspicious URLs and screenshots.
- Cybercrime report drafts.
- Device metadata and attestation results.
- API keys for VirusTotal, translation, and LLM providers.

## Primary Threats

| Threat | Mitigation |
| --- | --- |
| Malware breakout from visited URL | Container sandbox, disabled browser permissions, read-only filesystem, resource limits |
| False positives causing user harm | Confidence thresholds, explainability, user approval for reports |
| Unauthorized monitoring | Explicit consent, OS permission prompts, visible controls |
| WhatsApp policy violation | Notification listener only, no private chat scraping, no encryption bypass |
| Sensitive data leakage | Encryption at rest, minimal retention, scoped logs |
| API abuse | JWT, rate limits, device attestation, audit logs |
| Homoglyph and typosquatting phishing | Unicode normalization, domain similarity checks |
| Prompt injection in website content | Treat page content as untrusted data, no tool execution from page text |

## Privacy Controls

- User can pause monitoring.
- User can delete evidence.
- Local app stores only recent safety decisions by default.
- Server retention windows should be short and configurable.
