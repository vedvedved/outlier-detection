# Outlier Engine Processing Log

## Run: 2026-05-31 | Payload: daily_payload.csv (scraped 2026-05-18)

### Engine Parameters
- **Algorithm gate**: Views ≥ 10,000,000 OR (subs > 0 AND ratio ≥ 5.0)
- **Domain filter**: Natural health, Vedic lifestyle, wellness (keywords_to_search.txt)
- **Total rows scanned**: 106
- **Qualifying outliers identified**: 13

### Outliers — Sorted by Distribution Ratio (Signal B)

| # | Ratio | Views | Subs | Channel | URL |
|---|-------|-------|------|---------|-----|
| 1 | 1210.3× | 25,416 | 21 | Naturrel - Rediscover Health | https://www.youtube.com/shorts/MZ-HK3mRqRU |
| 2 | 88.9× | 978 | 11 | Sandeep Maheshwari Shorts | https://www.youtube.com/shorts/TxStv4dYlI4 |
| 3 | 74.2× | 17,141 | 231 | WhatIF Foods | https://www.youtube.com/shorts/N1I_lFMUZcs |
| 4 | 43.3× | 866,581 | 20,000 | Sai Bhajans | https://www.youtube.com/shorts/xl3JulDyR6s |
| 5 | 37.6× | 451 | 12 | alt foods™ | https://www.youtube.com/shorts/s5le9cdzLGo |
| 6 | 31.1× | 8,322 | 268 | Elmhurst® 1925 | https://www.youtube.com/shorts/0GucHvz3_Yk |
| 7 | 28.2× | 57,246 | 2,030 | Mom's Quick and Tasty | https://www.youtube.com/shorts/DJysR5WxGrY |
| 8 | 26.0× | 4,081 | 157 | Keldon Fischer | https://www.youtube.com/shorts/OExeeWdJSbc |
| 9 | 22.7× | 8,017 | 353 | Natural Antibiotics For Humans | https://www.youtube.com/shorts/xAlp53Fikv0 |
| 10 | 17.3× | 8,430 | 486 | Anya | https://www.youtube.com/shorts/me9OmCAh3f8 |
| 11 | 15.3× | 1,144 | 75 | Cooking With Camilla | https://www.youtube.com/shorts/LKEA5x3F8Is |
| 12 | 10.9× | 739 | 68 | Review & Unpack | https://www.youtube.com/shorts/dPQ0K2yc3nY |
| 13 | 10.2× | 1,138 | 112 | Moments with Anjali | https://www.youtube.com/shorts/osjXd7RnGF0 |

### Duplicate Check
- Cross-referenced against main tracker "Satvic Outlier Tracker" (ID: 1r6bO6z1Vo3lqKVvelK2g49sCxw9RC1mAvTWZ2E_nsX4)
- **Zero duplicates found** — none of the 13 URLs existed in the main tracker

### Output
- Created merge-ready Google Sheet in Drive:
  - **Title**: "Satvic Outlier Tracker - 13 New Rows READY TO MERGE - 2026-05-31"
  - **File ID**: 11XzUy9xHt0gJiJG0f6gJigVsW4fVIOQvsxHC-MCu4yY
  - Open and copy rows 2–14 → paste at bottom of main tracker to complete the merge

### Notes on Excluded Candidates
- `Neem and turmeric` by Raja Subramaniam (67 views, 33.5×): technically passes ratio gate but 67 absolute views is noise — excluded
- `Food blogger exposed` by Food Blogger Reality (69 views, 11.5×): expose of a food blogger, not health/Vedic content — excluded
- `Homemade Lemon Tea for Detox` by futurexfood (5 views, 5.0×): 5 views is noise — excluded
- Multiple non-health videos from keyword noise (anime, voodoo doll, cigarette ads, short films) — excluded at domain gate
