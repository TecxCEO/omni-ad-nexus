# Security Policy & Architecture Standards

## 1. Authentication & Access Control
- **Identity:** Support Email/Password (Argon2id hashing), OAuth2 (Google/GitHub), and mandatory TOTP Two-Factor Authentication (2FA) for Workspace Owners and Admins.
- **Session Management:** Use short-lived JWT access tokens (15 min) paired with HTTP-only, Secure, SameSite=Strict refresh tokens stored in Redis.
- **RBAC:** Enforce workspace-level Role-Based Access Control (`OWNER`, `ADMIN`, `MARKETER`, `VIEWER`) on every API route and database query.

## 2. Internet, Network & API Hardening
- **Transport & Headers:** Enforce TLS 1.3 in production, HSTS, strict Content-Security-Policy (CSP), X-Frame-Options: DENY, and strict CORS allowlists.
- **Input Validation & SSRF Defense:** Validate all incoming JSON and CSV payloads with Pydantic/Zod. Block private IP ranges (`127.0.0.0/8`, `10.0.0.0/8`, `169.254.169.254`) when the Product Pull Engine fetches external product URLs to prevent Server-Side Request Forgery (SSRF).
- **Rate Limiting:** Apply Redis token-bucket rate limiting (`60 req/min` on auth routes, `30 req/min` on AI generation endpoints).

## 3. Encrypted Credential Vault (Ad Networks)
- Never log or expose third-party OAuth tokens (Meta, Google Ads, TikTok, LinkedIn, X, Shopify).
- Encrypt all external access and refresh tokens at rest using **AES-256-GCM** with per-record initialization vectors (`iv`) derived from `VAULT_ENCRYPTION_KEY`.

## 4. Hardware & Firmware Product Integrity
- Any product flagged with `isHardwareProduct = true` (IoT devices, routers, embedded electronics) must pass integrity checks before global ad launch:
  1. **SHA-256 Checksum Validation:** Verify uploaded firmware packages or technical manifests against their declared SHA-256 digest.
  2. **SBOM Inspection:** Parse CycloneDX/SPDX Software Bill of Materials files to flag known critical CVEs before approving automated ad spend.
  3. **Audit Trail:** Record all verifications and key rotations in the immutable `SecurityAuditLog` table.
