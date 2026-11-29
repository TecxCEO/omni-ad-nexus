# Frontend Engineering & UI Skill

- **Framework:** Next.js 15 App Router (`apps/web`) with TypeScript strict mode, Tailwind CSS, and Shadcn/UI primitives.
- **State & Data Fetching:** Use TanStack Query for server state and optimistic UI updates when toggling campaigns or pushing/pulling products.
- **Component Rules:**
  - Never build monolithic single-file pages. Break dashboards into reusable components inside `apps/web/src/components/`.
  - Every data table (Products, Campaigns, Audit Logs) must include search, lifecycle/status filters (`NEW_LAUNCH` vs `LEGACY_STOCK`), pagination, and loading skeletons.
  - Include a live preview player in the AI Studio for `9:16` vertical video ads, audio voiceovers, multi-size banners, and rendered SEO blog articles.
