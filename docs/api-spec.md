# API Specification

Base URL: `/v1`

## POST `/analyze`

Analyzes a message or URL.

```json
{
  "source": "sms",
  "message_text": "KYC expiring. Visit https://example.test",
  "sender": "+911234567890",
  "region": "Bihar",
  "preferred_language": "hi",
  "device_metadata": {
    "platform": "android",
    "model": "Pixel",
    "attestation_token": "opaque-token"
  },
  "user_consent": true
}
```

## POST `/reports/{analysis_id}/approve`

Marks a generated cybercrime report as approved by the user. This API does not submit to a government service; it records user approval and returns prepared artifacts.

## GET `/analytics/summary`

Returns dashboard metrics from persisted analyses and report approvals.

## Risk Levels

| Score | Level |
| --- | --- |
| 1-3 | Low |
| 4-6 | Medium |
| 7-8 | High |
| 9-10 | Critical |
