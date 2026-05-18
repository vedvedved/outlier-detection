# YouTube Shorts & Instagram Reels Outlier Detector Engine

## Objective
Analyze daily video data dumps to identify high-retention "Niche Outliers" (videos where distribution broke out past the channel's subscriber/follower baseline) and log actionable creative insights.

## Evaluation Logic (The Algorithm Gate)
For every video processed from the scraper payload, calculate the Subscriber-to-View Ratio:
- Ratio = (Total Video Views) / (Channel Subscriber or Follower Count)

A video is categorized as a valid **Outlier** ONLY if it meets both conditions:
1. Total Views >= 10,000,000 (10M View Floor) OR Ratio >= 5.0 (5x distribution multiplier for smaller channels).
2. The content falls into the natural health, Vedic lifestyle, or wellness domains matching `keywords_to_search.txt`.

## Core Task Execution Steps
1. Read the keywords from `keywords_to_search.txt` to align thematic boundaries.
2. Parse the daily JSON/CSV scraper payload placed in the `/data` folder of this repository.
3. Apply the Evaluation Logic to isolate the top 1% algorithmic anomalies.
4. For each qualifying outlier, use the Web Browser tool to inspect the video content and analyze:
   - The Hook: The exact visual prop, psychological angle, or text overlay used in the first 3 seconds.
   - The Share Trigger: Why viewers are driven to share this video to their friends via DMs (e.g., group challenge, shocking revelation, highly relatable behavior).
5. Cross-reference the active Google Sheets Cloud Connector to ensure the Video URL does not already exist in the database.
6. Append newly discovered outliers to the connected spreadsheet tracking log.

## Google Sheets Output Schema
Log the data into the linked tracker sheet using the following explicit column order:
[ Post Name | Indian or International? | Name of YT Channel | Link on YouTube | Average views per Short, on the channel | YouTube Channel Size (subs) | Total views on YouTube | Is it also posted on Instagram? | Account name on Instagram | Link on Instagram | Average Views per Reel, on the page | Page follower count | Total views on Instagram | To replicate or not? ]

## System Error Handling
- If a channel has hidden subscriber/follower counts, default the channel baseline calculation to a flat 10,000,000 view filter gate.
- If duplicate URLs are found, skip row generation and proceed to the next candidate payload.
