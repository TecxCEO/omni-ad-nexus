# Worldwide Ad Network & Social Publisher Skill

- **Adapter Pattern:** Implement a unified `BaseAdNetworkAdapter` interface in `apps/api/services/ad_networks/` with concrete adapters for Meta, Google Ads, TikTok, YouTube, LinkedIn, and X.
- **Autonomous Optimization Loop:**
  - Every 6 hours, run a background worker to pull campaign metrics (`impressions`, `clicks`, `conversions`, `spend`).
  - Automatically pause underperforming ad creatives (CTR < 0.8% after 1,000 impressions) and reallocate daily budget toward winning variants.
  - Deduct usage credits from the workspace's `aiCreditsBalance` and report metered usage to Stripe.
