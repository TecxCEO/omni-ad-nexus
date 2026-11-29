# omni-ad-nexus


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
