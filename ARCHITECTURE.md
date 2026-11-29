# System Architecture: Omni-Ad Nexus

## 1. High-Level Topology
- **Frontend (`apps/web`):** Next.js 15 (App Router), TypeScript, Tailwind CSS, Shadcn/UI, TanStack Query.
- **Backend API & AI Orchestrator (`apps/api`):** Python FastAPI + Celery/Redis workers for asynchronous media rendering (video, audio, banners) and bulk product syncing.
- **Database (`packages/database`):** PostgreSQL 16 managed via Prisma ORM (or SQLAlchemy) with `pgvector` enabled for product similarity and trend clustering.
- **Object Storage:** S3-compatible storage (MinIO locally, AWS S3 / Cloudflare R2 in production) for storing generated video ads, audio voiceovers, banners, and verified firmware/product assets.
- **Billing & Metering:** Stripe Subscriptions + Stripe Usage-Based Billing (Metered Credits).

## 2. Core Data Flows
1. **Product Ingestion (Pull):** External store webhooks, REST APIs, or CSV uploads enter `apps/api/services/ingestion`. Items are deduplicated, tagged (`NEW_LAUNCH` vs `LEGACY_STOCK`), scored by the AI Impact Engine, and saved to PostgreSQL.
2. **Autonomous Content Generation:** Triggered automatically for high-impact products or manually by the user. Background workers invoke LLM/Media APIs to generate:
   - Multi-ratio Banners (`1:1`, `9:16`, `16:9`) -> Stored in S3.
   - Video + Voiceover Ads -> Assembled via FFmpeg worker -> Stored in S3.
   - SEO Blog Posts + JSON-LD Schema -> Published to internal headless CMS & external webhooks.
3. **Global Ad Push:** OAuth tokens stored in the AES-256 encrypted `AdAccountVault` are decrypted in memory by worker processes to push campaigns to Meta, Google, TikTok, YouTube, LinkedIn, and X.

## 3. Directory Contract
- `apps/web/src/app/(auth)/` — Login, Register, 2FA, OAuth callbacks.
- `apps/web/src/app/(dashboard)/` — Main SaaS workspace (Products, AI Studio, Campaigns, SEO Blog, Billing, Security Vault).
- `apps/api/routers/` — REST endpoints (`/auth`, `/products`, `/ai-studio`, `/campaigns`, `/billing`, `/security`).
- `apps/api/workers/` — Background tasks for scraping, video/banner rendering, and ad network syncing.
