# Security Documentation

## Security Principles

- Zero-trust service boundaries.
- Explicit consent before SMS or notification monitoring.
- No WhatsApp private chat scraping and no encryption bypass.
- Suspicious URLs are opened only in the backend sandbox.
- Local evidence and user settings are encrypted.
- JWT authentication with short access-token lifetime.
- Device attestation hooks for Android Play Integrity and iOS DeviceCheck/App Attest.
- Rate limiting and abuse detection on public APIs.

## Mobile Storage

The app uses an encrypted storage abstraction. Production builds should use:

- Android: Jetpack Security encrypted shared preferences or SQLCipher.
- iOS: Keychain for keys and encrypted SQLite/secure storage for data.

## Sandbox Hardening

Production sandbox containers should use:

- Read-only root filesystem.
- No host mounts.
- Disabled clipboard, camera, microphone, geolocation, and downloads unless explicitly captured to isolated temp storage.
- Per-request container or Firecracker-style microVM isolation for high-risk environments.
- Egress allowlist/proxy with DNS logging.
- Seccomp/AppArmor profile.
- CPU, memory, process, and timeout limits.

## Reporting Safety

Reports are drafts. The system must obtain user approval before submission or forwarding. Reports include only the minimum evidence required for a complaint.
