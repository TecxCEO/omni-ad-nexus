# omni-ad-nexus

<div align="center">

# ⚡ Omni-Ad Nexus
**Autonomous AI Advertising, Product Syndication & Digital Marketing SaaS Platform**

[![Security Audit](https://shields.io)](./SECURITY.md)
[![AI Agent Ready](https://shields.io)](./AGENTS.md)
[![Stack](https://shields.io)](./ARCHITECTURE.md)
[![Billing](https://shields.io)](./PRD.md)

[Architecture](./ARCHITECTURE.md) • [Product Specs](./PRD.md) • [Security Policy](./SECURITY.md) • [AI Agent Rules](./AGENTS.md) • [Project Wiki](../../wiki)

</div>

---

## 🚀 Overview

**Omni-Ad Nexus** is an autonomous, multi-tenant full-stack platform designed for brands, merchants, and agencies. Users can register self-service accounts, **pull** existing catalogs or **push** brand-new product launches, and let autonomous AI agents generate high-converting **video ads, neural voiceovers, multi-size banners, and SEO blog content**—then deploy and optimize campaigns across global ad networks automatically.

> **Built for Autonomous AI Coders:** This repository follows an **Agent-First Blueprint**. Instead of single-file HTML demos, every directory, schema, security rule, and UI token is codified in Markdown contracts (`AGENTS.md`, `PRD.md`, `ARCHITECTURE.md`, `DESIGN.md`, `SECURITY.md`, and `TASKS.md`) so AI coding agents can build, test, and verify the entire platform end-to-end.

---

## ✨ Core Features

* **🔐 Multi-Tenant Accounts & Encrypted Vault:** Self-service user registration, RBAC (`OWNER`, `ADMIN`, `MARKETER`, `VIEWER`), TOTP 2FA, and an **AES-256-GCM** encrypted vault for third-party ad network OAuth tokens.
* **🔄 New & Legacy Product Push/Pull Engine:** Import products via REST/GraphQL APIs, CSV feeds, or store webhooks. Automatically tags **New Launches** vs. **Legacy Stock** and assigns an **AI Impact Score (`0–100`)**.
* **🎬 Autonomous AI Creative & SEO Studio:**
  * **Multi-Ratio Banners:** `1:1`, `9:16`, and `16:9` ad creatives tailored to product categories.
  * **Video & Audio Ads:** Hook-driven scripts, HD AI voiceover synthesis, and short-form vertical video rendering.
  * **Automated SEO & Blogging:** Long-form SEO articles, keyword clustering, and `Product` + `Article` JSON-LD structured data.
* **🌍 Worldwide Ad Network Syndication:** Unified adapters for **Meta, Google Ads, TikTok, YouTube, LinkedIn, and X** with automated A/B testing and budget reallocation.
* **🛡️ Hardware, Network & Firmware Security:** SSRF-hardened URL ingestion, Redis rate limiting, automated GitHub SAST/secret scanning, and **SHA-256 + SBOM verification** for hardware/IoT product listings.
* **💳 Customer Billing & Monetization:** Stripe subscription tiers, AI credit wallets, and metered ad-spend billing.

---

## 🏗️ System Architecture

```text
[Next.js 15 Dashboard] ──(HTTPS / REST)──> [FastAPI Gateway & Auth]
                                                  │
                  ┌───────────────────────────────┼───────────────────────────────┐
                  ▼                               ▼                               ▼
       [PostgreSQL + pgvector]             [Redis Queue]                 [S3 / MinIO Storage]
       (Users, Products, Vault)           (Celery Workers)              (Videos, Audio, Banners)
                                                  │
                                                  ▼
                                 [Autonomous AI & Ad Workers]
                          (LLMs • TTS • FFmpeg • Global Ad APIs)
```

---

## 📂 Repository Structure

```text
omni-ad-nexus/
├── .ai/skills/                 # Modular AI agent playbooks (Frontend, Media, Ads, Security)
├── .github/workflows/          # Automated Gitleaks, Semgrep SAST & dependency audits
├── apps/
│   ├── web/                    # Next.js 15 App Router full-stack frontend
│   └── api/                    # FastAPI backend & Celery AI media/ad workers
├── packages/
│   ├── database/               # Prisma schema (Users, Products, Assets, Campaigns, AuditLogs)
│   └── shared-types/           # End-to-end TypeScript contracts
├── AGENTS.md                   # Master execution rules for AI coding agents
├── ARCHITECTURE.md             # System topology & tech stack specification
├── DESIGN.md                   # UI/UX color tokens, typography & dashboard layouts
├── PRD.md                      # Complete product requirements document
├── SECURITY.md                 # AppSec, network hardening & firmware verification standards
├── TASKS.md                    # Ordered Phase 1–7 autonomous build checklist
└── docker-compose.yml          # Local PostgreSQL (pgvector), Redis & MinIO infrastructure
```

---

## ⚡ Quick Start

### 1. Start Local Infrastructure
```bash
cp .env.example .env
docker-compose up -d
```

### 2. Launch with an Autonomous AI Coding Agent
Open this repository in **Claude Code**, **Cursor**, or **GitHub Copilot Workspace** and run:
```text
Read AGENTS.md, PRD.md, ARCHITECTURE.md, DESIGN.md, and SECURITY.md. 
Execute TASKS.md sequentially from Phase 1 through Phase 7. 
Verify builds and automated tests at each milestone and commit your progress.
```

---

## 📖 Documentation & Wiki

* **[Wiki Home](../../wiki)** — Platform overview and feature matrix
* **[Architecture & Tech Stack](../../wiki/Architecture-&-Tech-Stack)** — Database schema and worker pipelines
* **[Autonomous AI Agent Guide](../../wiki/Autonomous-AI-Agent-Guide)** — How AI agents execute `TASKS.md`
* **[Product Push-Pull & Ad Pipeline](../../wiki/Product-Push-Pull-&-Ad-Pipeline)** — Scoring and syndication workflows
* **[Security & Firmware Verification](../../wiki/Security-&-Firmware-Verification)** — Encryption, SSRF defense, and SBOM checks
* **[Deployment & Billing](../../wiki/Deployment-&-Billing)** — Local setup and Stripe metering

* 
open the repo in your AI coding agent and tell it: "Read AGENTS.md and execute TASKS.md sequentially.
```
omni-ad-nexus/
├── .ai/                              # Modular AI Agent Skills & Rules
│   ├── skills/
│   │   ├── frontend-design.md        # UI/UX & multi-page app rules
│   │   ├── ai-media-pipeline.md      # Video, audio, banner & blog generation
│   │   ├── social-ad-publisher.md    # Meta, Google, TikTok, X API integrations
│   │   └── defensive-security.md     # AppSec, network hardening & firmware checks
│   └── prompts/
│       └── autonomous-loop.md        # Step-by-step build & test workflow
├── .github/
│   └── workflows/
│       ├── security-audit.yml        # Automated SAST, dependency & secret scanning
│       └── ci-test.yml               # Automated build & end-to-end testing
├── apps/
│   ├── web/                          # Next.js (App Router) Full-Stack Frontend
│   └── api/                          # FastAPI / Node.js Backend & AI Orchestrator
├── packages/
│   ├── database/                     # Prisma/Drizzle schemas (Users, Products, Ads, Billing)
│   └── shared-types/                 # End-to-end TypeScript contracts
├── AGENTS.md                         # Master entry point for ALL AI coding agents
├── ARCHITECTURE.md                   # System blueprint, data flow & tech stack
├── DESIGN.md                         # Brand tokens, layouts & component rules
├── PRD.md                            # Full product requirements & feature specs
├── SECURITY.md                       # Network, API & hardware/firmware security policy
├── TASKS.md                          # Ordered execution checklist for the AI agent
├── docker-compose.yml                # Local Postgres, Redis & MinIO (media storage)
└── .env.example                      # Required API keys (Stripe, LLMs, Ad Networks)
```

Recommended Open-Source GitHub Repositories to Connect

To give your AI coder even stronger capabilities without reinventing the wheel, you can install or reference these proven open-source repositories alongside your project:
• Agent Skills & Guardrails: ComposioHQ / awesome-claude-skills or obra / superpowers — Gives your coding agent structured test-driven development (TDD) and systematic debugging workflows.
"https://github.com/ComposioHQ/awesome-claude-skills.git"

• Codebase Mapping: Graphify-Labs / graphify — Turns your growing monorepo into a queryable knowledge graph so the AI understands how database schemas, APIs, and UI components connect.

https://github.com/Graphify-Labs/graphify.git

• UI/UX Design Systems: jangtrinh / awesome-ai-design — Provides DESIGN.md templates and UI/UX rules so your platform looks like a polished commercial SaaS product.

https://github.com/jangtrinh/awesome-ai-design.git

• Workflow Orchestration: n8n-io / n8n or langgenius / dify — Useful if you want visual, self-hosted agent pipelines to connect your platform to 400+ external social media and marketing APIs.

https://github.com/n8n-io/n8n.git

## How to Launch Your AI Coder

Open the repository inside your AI coding agent (such as Claude Code, Cursor, or GitHub Copilot Workspace) and give it this single prompt:

```
"Read AGENTS.md, PRD.md, ARCHITECTURE.md, DESIGN.md, and SECURITY.md. Start local infrastructure with docker-compose up -d, then execute TASKS.md from Phase 1 through Phase 7. Do not build single-HTML demos; build the complete full-stack Next.js and FastAPI platform, verify builds and tests at every phase, and commit each completed milestone."
```
