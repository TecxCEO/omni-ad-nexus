import os
import json
import uuid
import hashlib
import boto3
from celery import Celery
from openai import OpenAI
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
celery_app = Celery("omni_ad_workers", broker=REDIS_URL, backend=REDIS_URL)

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

s3_client = boto3.client(
    "s3",
    endpoint_url=os.getenv("S3_ENDPOINT", "http://localhost:9000"),
    aws_access_key_id=os.getenv("S3_ACCESS_KEY", "minioadmin"),
    aws_secret_access_key=os.getenv("S3_SECRET_KEY", "minioadminpassword"),
)
BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "omni-ad-media")


def calculate_impact_score(price: float, lifecycle: str, margin_pct: float = 40.0) -> float:
    """Scores a product from 0-100 to prioritize autonomous ad spend."""
    base = min(margin_pct * 1.2, 50.0)
    lifecycle_bonus = 35.0 if lifecycle == "NEW_LAUNCH" else 20.0
    price_factor = 15.0 if 25.0 <= price <= 500.0 else 8.0
    return round(min(base + lifecycle_bonus + price_factor, 100.0), 2)


def verify_firmware_integrity(file_bytes: bytes, expected_sha256: str) -> bool:
    """Validates SHA-256 digest for hardware/IoT product firmware assets."""
    actual_hash = hashlib.sha256(file_bytes).hexdigest()
    return actual_hash.lower() == expected_sha256.strip().lower()


def decrypt_ad_token(encrypted_hex: str, iv_hex: str) -> str:
    """Decrypts third-party ad network OAuth tokens in memory using AES-256-GCM."""
    key = bytes.fromhex(os.environ["VAULT_ENCRYPTION_KEY"])
    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(bytes.fromhex(iv_hex), bytes.fromhex(encrypted_hex), None)
    return plaintext.decode("utf-8")


@celery_app.task(bind=True, max_retries=3)
def generate_full_campaign_assets(self, product_data: dict):
    """
    Autonomously generates:
    1. Multi-platform Ad Copy & Video Script
    2. AI Voiceover Audio (MP3) stored in S3/MinIO
    3. SEO Blog Article + JSON-LD Schema
    """
    product_id = product_data["id"]
    title = product_data["title"]
    description = product_data["description"]
    lifecycle = product_data.get("lifecycle", "NEW_LAUNCH")

    # 1. Generate Marketing Kit & SEO Blog via LLM
    angle = "brand-new innovation launch" if lifecycle == "NEW_LAUNCH" else "proven bestseller special offer"
    prompt = f"""
    Create a complete digital marketing & SEO package for this product ({angle}):
    Product: {title}
    Details: {description}

    Return valid JSON with keys:
    - "video_script": 25-second high-converting TikTok/Reels script
    - "ad_headlines": list of 5 punchy ad headlines
    - "seo_title": meta title under 60 chars
    - "seo_description": meta description under 155 chars
    - "keywords": list of 10 high-intent SEO keywords
    - "blog_markdown": 800-word SEO blog post with H2/H3 headings
    """

    completion = openai_client.chat.completions.create(
        model="gpt-4o",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": "You are an autonomous growth marketing and SEO engine."},
            {"role": "user", "content": prompt},
        ],
    )
    marketing_kit = json.loads(completion.choices[0].message.content)

    # 2. Synthesize AI Voiceover Audio for Video Ads
    audio_key = f"products/{product_id}/voiceover_{uuid.uuid4().hex[:8]}.mp3"
    speech_response = openai_client.audio.speech.create(
        model="tts-1-hd",
        voice="nova",
        input=marketing_kit["video_script"],
    )
    s3_client.put_object(
        Bucket=BUCKET_NAME,
        Key=audio_key,
        Body=speech_response.content,
        ContentType="audio/mpeg",
    )

    # 3. Build JSON-LD Structured Data for Search Engines
    json_ld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": title,
        "description": marketing_kit["seo_description"],
        "offers": {
            "@type": "Offer",
            "priceCurrency": product_data.get("currency", "USD"),
            "price": str(product_data.get("price", "0.00")),
            "availability": "https://schema.orgInStock",
        },
    }

    return {
        "product_id": product_id,
        "status": "COMPLETED",
        "audio_storage_key": audio_key,
        "marketing_kit": marketing_kit,
        "json_ld_schema": json_ld,
    }
  
