# Autonomous Engineering Directives

## Core Rules
1. **No Single-File Prototypes:** Build a modular, production-grade full-stack monorepo (`apps/web`, `apps/api`, `packages/database`). Never output standalone `.html` demos.
2. **Execution Loop:** Read `PRD.md`, `ARCHITECTURE.md`, and `SECURITY.md`. Pick the next unchecked task in `TASKS.md`, write the implementation, write automated tests, run `npm run build` and `npm test`, and mark the task `[x]` only when all checks pass.
3. **Security First:** Apply `.ai/skills/defensive-security.md` to every endpoint, file upload, and external API integration. Never hardcode secrets.
4. **Design Fidelity:** Follow `DESIGN.md` strictly for all dashboards, product catalogs, and campaign builders.
