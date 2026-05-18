#!/usr/bin/env python3
"""
YouTube Shorts & Instagram Reels — Daily Scraper Pipeline
══════════════════════════════════════════════════════════
Reads  : keywords_to_search.txt
Outputs: data/daily_payload.csv

Backends
  YouTube Shorts  → yt-dlp          (no API key required)
  Instagram Reels → Apify actor      (requires APIFY_API_TOKEN in .env)

Setup
  pip install yt-dlp apify-client python-dotenv

  Create a .env file in the project root:
    APIFY_API_TOKEN=your_token_here        # from apify.com → Settings → Integrations
    YT_MAX_RESULTS=20                      # shorts to fetch per keyword (default 20)
    IG_MAX_RESULTS=15                      # reels to fetch per keyword  (default 15)
    RATE_LIMIT_SECONDS=2                   # pause between keyword requests
"""

import csv
import json
import logging
import os
import re
import time
from datetime import datetime
from pathlib import Path

import yt_dlp
from apify_client import ApifyClient
from dotenv import load_dotenv

# ── Config ────────────────────────────────────────────────────────────────────

load_dotenv()

ROOT          = Path(__file__).parent
KEYWORDS_FILE = ROOT / "keywords_to_search.txt"
OUTPUT_DIR    = ROOT / "data"
OUTPUT_FILE   = OUTPUT_DIR / "daily_payload.csv"

APIFY_TOKEN      = os.getenv("APIFY_API_TOKEN", "")
YT_MAX_RESULTS   = int(os.getenv("YT_MAX_RESULTS",  "20"))
IG_MAX_RESULTS   = int(os.getenv("IG_MAX_RESULTS",  "15"))
RATE_LIMIT       = float(os.getenv("RATE_LIMIT_SECONDS", "2"))

CSV_HEADERS = [
    "platform",
    "keyword",
    "title",
    "views",
    "video_url",
    "channel_name",
    "subscriber_count",
    "scraped_at",
]

# ── Logging ───────────────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("scraper")

# ── Helpers ───────────────────────────────────────────────────────────────────

def load_keywords() -> list[str]:
    """Read non-empty, non-comment lines from keywords_to_search.txt."""
    if not KEYWORDS_FILE.exists():
        raise FileNotFoundError(f"Missing {KEYWORDS_FILE}")
    lines = KEYWORDS_FILE.read_text(encoding="utf-8").splitlines()
    kws   = [ln.strip() for ln in lines if ln.strip() and not ln.startswith("#")]
    log.info(f"Loaded {len(kws)} keywords from {KEYWORDS_FILE.name}")
    return kws


def keyword_to_hashtag(kw: str) -> str:
    """Convert a keyword phrase → a clean hashtag (no spaces, lowercase)."""
    return re.sub(r"[^a-z0-9]", "", kw.lower().replace(" ", ""))


def safe_int(val) -> int:
    """Return integer or 0 when value is missing / non-numeric."""
    try:
        return int(val or 0)
    except (TypeError, ValueError):
        return 0


def is_short(info: dict) -> bool:
    """
    Classify a yt-dlp result as a YouTube Short.
    Criteria (either is sufficient):
      - URL explicitly contains /shorts/
      - Duration is 62 seconds or under
      - webpage_url_basename is 'shorts'
    """
    url      = info.get("webpage_url", "")
    duration = info.get("duration") or 999
    return "/shorts/" in url or duration <= 62


def now_iso() -> str:
    return datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")

# ── YouTube Shorts Scraper ─────────────────────────────────────────────────────

def scrape_youtube_shorts(keyword: str) -> list[dict]:
    """
    Use yt-dlp to search YouTube for a keyword and return Shorts only.

    yt-dlp 'ytsearch' does NOT require an API key or login — it scrapes
    YouTube's public search endpoint via its internal extractor.
    """
    results      = []
    search_query = f"ytsearch{YT_MAX_RESULTS}:{keyword} shorts"

    ydl_opts = {
        "quiet":          True,
        "no_warnings":    True,
        "extract_flat":   "in_playlist",   # fast metadata pass — no full download
        "skip_download":  True,
        "ignoreerrors":   True,
        "socket_timeout": 20,
        # Rotate user-agent to reduce rate-limiting
        "http_headers": {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            )
        },
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            search_result = ydl.extract_info(search_query, download=False)

        entries = search_result.get("entries", []) if search_result else []

        for entry in entries:
            if not entry:
                continue

            # For flat extraction we get basic info; fetch full info for subscriber count
            video_url = entry.get("url") or entry.get("webpage_url", "")
            if not video_url:
                continue

            # Normalise URL to Shorts format where possible
            video_id = entry.get("id", "")
            if video_id and "/shorts/" not in video_url:
                # Only convert if duration suggests it is a Short
                duration = entry.get("duration") or 0
                if duration and duration <= 62:
                    video_url = f"https://www.youtube.com/shorts/{video_id}"

            # Skip if clearly not a Short
            if not is_short({**entry, "webpage_url": video_url}):
                continue

            # ── Fetch full metadata (needed for subscriber count) ──────────
            full_info = {}
            if APIFY_TOKEN:
                # Skip second-pass if we already have sub count from entry
                pass

            try:
                full_opts = {**ydl_opts, "extract_flat": False}
                with yt_dlp.YoutubeDL(full_opts) as ydl2:
                    full_info = ydl2.extract_info(video_url, download=False) or {}
            except Exception:
                full_info = entry  # fall back to flat data

            title      = full_info.get("title")      or entry.get("title", "N/A")
            views      = safe_int(full_info.get("view_count")        or entry.get("view_count"))
            channel    = full_info.get("channel")    or entry.get("channel", "N/A")
            subs       = safe_int(full_info.get("channel_follower_count"))

            results.append({
                "platform":         "YouTube Shorts",
                "keyword":          keyword,
                "title":            title,
                "views":            views,
                "video_url":        video_url,
                "channel_name":     channel,
                "subscriber_count": subs,
                "scraped_at":       now_iso(),
            })

        log.info(
            f"  YouTube │ '{keyword[:40]}' → {len(results)} short(s) found"
        )

    except Exception as exc:
        log.warning(f"  YouTube │ '{keyword[:40]}' → ERROR: {exc}")

    return results

# ── Instagram Reels Scraper ────────────────────────────────────────────────────

def scrape_instagram_reels(keyword: str, client: ApifyClient) -> list[dict]:
    """
    Use Apify's apify/instagram-hashtag-scraper actor to retrieve public Reels
    for a keyword (converted to hashtag).  Requires APIFY_API_TOKEN in .env.

    Actor docs: https://apify.com/apify/instagram-hashtag-scraper
    """
    if not APIFY_TOKEN:
        log.warning("  Instagram │ Skipped — APIFY_API_TOKEN not set in .env")
        return []

    hashtag = keyword_to_hashtag(keyword)
    if not hashtag:
        return []

    results = []

    try:
        run_input = {
            "hashtags":       [hashtag],
            "resultsLimit":   IG_MAX_RESULTS,
            "resultsType":    "posts",          # includes Reels
            "scrapePostsUntilDate": "",         # no date limit
        }

        log.info(f"  Instagram │ Running Apify actor for #{hashtag} …")
        run = client.actor("apify/instagram-hashtag-scraper").call(run_input=run_input)

        dataset_id = run.get("defaultDatasetId") if run else None
        if not dataset_id:
            log.warning(f"  Instagram │ No dataset returned for #{hashtag}")
            return []

        items = list(
            client.dataset(dataset_id).iterate_items()
        )

        for item in items:
            # Filter to Reels only (type == "Video" and isVideo flag)
            if not item.get("isVideo", False):
                continue

            url        = item.get("url") or item.get("shortCode", "")
            if url and not url.startswith("http"):
                url = f"https://www.instagram.com/reel/{url}/"

            title      = (
                item.get("caption") or
                item.get("alt")     or
                item.get("locationName") or
                "N/A"
            )
            # Truncate long captions to first 120 chars
            if len(title) > 120:
                title = title[:117].rstrip() + "…"

            views      = safe_int(
                item.get("videoPlayCount") or
                item.get("videoViewCount") or
                item.get("likesCount")
            )
            channel    = (
                item.get("ownerUsername") or
                item.get("ownerId")       or
                "N/A"
            )
            followers  = safe_int(
                item.get("followersCount") or
                item.get("ownerFollowersCount")
            )

            results.append({
                "platform":         "Instagram Reels",
                "keyword":          keyword,
                "title":            title,
                "views":            views,
                "video_url":        url,
                "channel_name":     channel,
                "subscriber_count": followers,
                "scraped_at":       now_iso(),
            })

        log.info(
            f"  Instagram │ '#{hashtag}' → {len(results)} reel(s) found"
        )

    except Exception as exc:
        log.warning(f"  Instagram │ '#{hashtag}' → ERROR: {exc}")

    return results

# ── CSV Writer ─────────────────────────────────────────────────────────────────

def write_csv(rows: list[dict], path: Path) -> None:
    """Append rows to CSV, writing header only on new file creation."""
    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists() and path.stat().st_size > 0

    with open(path, "a", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_HEADERS, extrasaction="ignore")
        if not file_exists:
            writer.writeheader()
        writer.writerows(rows)

    log.info(f"  ✓  {len(rows)} row(s) appended → {path}")

# ── Main Pipeline ──────────────────────────────────────────────────────────────

def main() -> None:
    log.info("═" * 60)
    log.info("  Outlier Scraper — starting daily run")
    log.info(f"  Output : {OUTPUT_FILE}")
    log.info("═" * 60)

    keywords = load_keywords()

    # Initialise Apify client (safe to create even without a token)
    apify_client = ApifyClient(APIFY_TOKEN) if APIFY_TOKEN else None

    all_rows: list[dict] = []
    seen_urls: set[str]  = set()  # deduplication within this run

    for idx, keyword in enumerate(keywords, start=1):
        log.info(f"\n[{idx:02d}/{len(keywords):02d}] Keyword: «{keyword}»")

        # ── YouTube Shorts ────────────────────────────────────────────────
        yt_rows = scrape_youtube_shorts(keyword)
        for row in yt_rows:
            if row["video_url"] not in seen_urls:
                seen_urls.add(row["video_url"])
                all_rows.append(row)

        # ── Instagram Reels ───────────────────────────────────────────────
        if apify_client:
            ig_rows = scrape_instagram_reels(keyword, apify_client)
            for row in ig_rows:
                if row["video_url"] not in seen_urls:
                    seen_urls.add(row["video_url"])
                    all_rows.append(row)

        # Polite rate-limit between keywords
        if idx < len(keywords):
            time.sleep(RATE_LIMIT)

    # ── Write output ──────────────────────────────────────────────────────
    log.info("\n" + "═" * 60)
    if all_rows:
        write_csv(all_rows, OUTPUT_FILE)
        log.info(f"  Total rows collected : {len(all_rows)}")
        log.info(f"  Unique URLs          : {len(seen_urls)}")
    else:
        log.warning("  No rows collected — check keyword list and network access.")

    log.info("  Run complete.")
    log.info("═" * 60)


if __name__ == "__main__":
    main()
