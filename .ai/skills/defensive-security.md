# Defensive Security & Hardening Skill

When writing backend, infrastructure, or product-ingestion code, enforce these controls:

1. **Application & Internet Security (AppSec):**
   - Enforce strict Zod/Pydantic schema validation on all incoming payloads to prevent SQLi, XSS, and SSRF.
   - Implement HTTP-only Secure cookies, CSRF protection, strict Content-Security-Policy (CSP) headers, and Redis-backed rate limiting on auth and AI endpoints.
   - Encrypt all third-party OAuth tokens and ad-network API keys at rest using AES-256-GCM.

2. **Hardware & Firmware Product Verification (When Applicable):**
   - For electronics, IoT, or firmware-backed products pushed to the platform, require SHA-256 checksum validation and cryptographic signature verification on uploaded firmware binaries or spec sheets.
   - Scan uploaded archives in an isolated sandbox and generate a Software Bill of Materials (SBOM) record before publishing the product listing.

3. **Automated Auditing:**
   - Ensure `.github/workflows/security-audit.yml` runs dependency vulnerability scans (`npm audit` / `pip-audit`) and static code analysis on every commit.
