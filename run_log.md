# Daily Run Log

Tracks each automated run of the outlier detection engine.

---

## 2026-06-25 — Run Status: NO NEW ROWS (Stale Payload, Day 11)

- **Payload file:** `data/daily_payload.csv`
- **Payload scraped:** 2026-05-18 (38 days old)
- **Rows in payload:** 106
- **Outliers qualifying by algorithm gate:** 13 (all duplicates)
- **New rows added to tracker:** 0
- **Reason:** All 13 qualifying outliers (ratio ≥ 5x, health/Vedic domain match) were already merged into the master tracker on 2026-06-14. De-duplication rule: skip row generation for existing URLs.
- **Gap:** June 15–25 = 11 consecutive days of stale payload
- **Google Sheets status log:** [2026-06-25 Status](https://docs.google.com/spreadsheets/d/1r_nmeKwqwFeMwNg9RuFTgSqFa5eW9i57iQh6uxZELnU/edit)
- **Action required:** Drop a fresh scraper payload into `/data/` to resume outlier discovery

---

## 2026-06-24 — Run Status: NO NEW ROWS (Stale Payload, Day 10)

- Payload scraped 2026-05-18 (37 days old); 13 qualifying outliers all already merged 2026-06-14; 0 new additions.

## 2026-06-23 — Run Status: NO NEW ROWS (Stale Payload, Day 9)

- Payload scraped 2026-05-18 (36 days old); 13 qualifying outliers all already merged 2026-06-14; 0 new additions.

## 2026-06-22 — Run Status: NO NEW ROWS (Stale Payload, Day 8)

- Payload scraped 2026-05-18 (35 days old); 13 qualifying outliers all already merged 2026-06-14; 0 new additions.

## 2026-06-21 — Run Status: NO NEW ROWS (Stale Payload, Day 7)

- Payload scraped 2026-05-18 (34 days old); 13 qualifying outliers all already merged 2026-06-14; 0 new additions.

## 2026-06-14 — Run Status: 13 NEW ROWS MERGED (Last Successful Run)

- **Payload scraped:** 2026-05-18
- **13 qualifying outliers identified and logged to master tracker.**
- Top outliers by Signal B (views ÷ subs):
  1. Detox Masala Tea (Naturrel) — 1210.3x ratio, 25,416 views / 21 subs
  2. 32 Times Chewing Food (Sandeep Maheshwari Shorts) — 88.9x, 978 views / 11 subs
  3. Switch to BamNut Milk (WhatIF Foods) — 74.2x, 17,141 views / 231 subs
  4. Food prayer Brahmarpanam (Sai Bhajans) — 43.3x, 866,581 views / 20,000 subs
  5. alt foods Plant-Based Milks — 37.6x, 451 views / 12 subs
  6. What's In Your Almond Milk? (Elmhurst 1925) — 31.1x, 8,322 views / 268 subs
  7. Replace tea/Coffee with health drink (Mom's Quick and Tasty) — 28.2x, 57,246 views / 2,030 subs
  8. Vegan Evaporated Milk (Keldon Fischer) — 26.0x, 4,081 views / 157 subs
  9. Neem and Turmeric Instant Effects (Natural Antibiotics) — 22.7x, 8,017 views / 353 subs
  10. Health Benefits Walking Barefoot (Anya) — 17.3x, 8,430 views / 486 subs
  11. How To Soak Almonds (Cooking With Camilla) — 15.25x, 1,144 views / 75 subs
  12. Namhya Liver Cleansing Tea Unboxing — 10.87x, 739 views / 68 subs
  13. Satvic Diet Day 1 (Moments with Anjali) — 10.16x, 1,138 views / 112 subs
