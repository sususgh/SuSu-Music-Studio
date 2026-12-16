# Security notes

- API routes require a configured bearer token. The example placeholder is intentionally rejected.
- Keep .env private and out of version control.
- The web UI stores the access token in browser local storage on that device.
- Restrict LAN access to a trusted network.
- Do not expose port 8000 directly to the public internet.
- For off-site access, use a private VPN or a correctly configured HTTPS reverse proxy.
- AI API keys are read from server environment variables and are never returned by the config endpoint.
- This early build does not yet include QR pairing, per-user accounts, rate limiting or an encrypted credential vault.
