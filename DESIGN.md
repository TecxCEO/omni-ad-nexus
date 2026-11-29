# Design System & UI Guidelines

## 1. Visual Aesthetic
- **Theme:** High-contrast "Command Center" SaaS aesthetic supporting both Dark Mode (default `#09090B` slate-black background) and Light Mode (`#FAFAFA`).
- **Accent Colors:**
  - Primary Action: Electric Indigo (`#4F46E5` / hover `#4338CA`)
  - AI Generation / Magic Glow: Violet-Cyan Gradient (`linear-gradient(135deg, #6366F1, #06B6D4)`)
  - Status Badges: Emerald (`#10B981`) for `NEW_LAUNCH` / Active Ads, Amber (`#F59E0B`) for `LEGACY_STOCK`, Rose (`#EF4444`) for Security Alerts.
- **Typography:** `Inter` for UI controls and body text; `JetBrains Mono` for API keys, SKUs, SHA-256 firmware hashes, and ad metrics.

## 2. Layout Architecture
- **App Shell:** Fixed left sidebar (`240px` collapsible) + top utility bar (Workspace switcher, Credit Balance pill, Global Search `Cmd+K`, User Profile) + scrollable main canvas.
- **Required Core Views:**
  1. **Executive Overview:** Real-time ROAS, Total Ad Spend, Active Campaigns, AI Credits Remaining, and Top High-Impact Products.
  2. **Product Hub (Push/Pull):** Filterable data table separating `New Launches` and `Legacy/Old Stock` with one-click "Auto-Promote" and "Sync to Store" buttons.
  3. **AI Creative Studio:** Split-screen editor showing generated Video Ads, Audio Voiceovers, Multi-Size Banners, and SEO Blog previews side-by-side.
  4. **Global Ad Launcher:** Multi-network toggle matrix (Meta, Google, TikTok, X, LinkedIn) with autonomous budget allocation sliders.
  5. **Security & Firmware Vault:** OAuth connection manager and cryptographic verification status for hardware/electronics listings.
