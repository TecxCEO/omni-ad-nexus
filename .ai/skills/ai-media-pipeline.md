# Autonomous AI Media & SEO Pipeline Skill

- **Asynchronous Execution:** Never block HTTP request threads for AI generation. Enqueue all media jobs into Redis (`celery` queue) and return a `job_id` for real-time status polling.
- **Asset Generation Rules:**
  1. **Product Impact Scoring:** Score every pulled/pushed product (`0-100`) based on profit margin, category trend velocity, and seasonal demand. Auto-trigger ad generation for products scoring `>= 75`.
  2. **Banners (`1:1`, `9:16`, `16:9`):** Generate high-contrast product hero banners with clear call-to-action overlays and upload to S3/MinIO.
  3. **Video & Audio Ads:** Generate a 15–30 second hook-driven script, synthesize natural voiceover audio (MP3/WAV), and assemble vertical video ads using FFmpeg.
  4. **SEO & Blog Content:** Generate a 1,200+ word SEO-optimized article with H1/H2/H3 structure, meta description, target keywords, and valid `Product` + `Article` JSON-LD structured data.
