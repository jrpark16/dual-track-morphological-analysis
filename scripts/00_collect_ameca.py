# -*- coding: utf-8 -*-
"""
Step 0: Collection of the Ameca comment subset through the official YouTube
Data API v3.

The original Track B dataset attributed video ID RIz3klPET3o to "Ameca";
verification showed that ID is unrelated to humanoid robots, so the Ameca
subset is taken from the genuine official demonstration video:

  IPukuYb9xWw  "Ameca Humanoid Robot AI Platform" (Engineered Arts)

Endpoint : commentThreads.list (part=snippet, textFormat=html, order=relevance)
Scope    : top-level comments in relevance ("top comments") ordering, capped at
           900 to keep the per-video volume comparable to the other videos.
Fields   : video id, comment text (textDisplay), like count. No author name,
           channel id or timestamp is stored.
Key      : read from the environment variable YT_API_KEY.

Output: output/ameca_comments_api.csv (+ output/ameca_api_collection_log.json)
"""
import sys, os, json, time, datetime
from pathlib import Path
import requests
import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)
VIDEO_ID = "IPukuYb9xWw"
CAP = 900
URL = "https://www.googleapis.com/youtube/v3/commentThreads"

key = os.environ.get("YT_API_KEY")
if not key:
    sys.exit("Set the environment variable YT_API_KEY to a YouTube Data API v3 key.")

rows, page_token, n_calls = [], None, 0
while len(rows) < CAP:
    params = {"part": "snippet", "videoId": VIDEO_ID, "order": "relevance",
              "textFormat": "html", "maxResults": 100, "key": key}
    if page_token:
        params["pageToken"] = page_token
    r = requests.get(URL, params=params, timeout=30)
    n_calls += 1
    if r.status_code != 200:
        sys.exit(f"API error {r.status_code}: {r.json().get('error', {}).get('message')}")
    data = r.json()
    for item in data.get("items", []):
        s = item["snippet"]["topLevelComment"]["snippet"]
        rows.append({"Video_ID": VIDEO_ID, "Comment": s.get("textDisplay", ""),
                     "Likes": int(s.get("likeCount", 0)), "Source_Video": "Ameca"})
        if len(rows) >= CAP:
            break
    page_token = data.get("nextPageToken")
    if not page_token:
        break
    time.sleep(0.2)

df = pd.DataFrame(rows)
df.to_csv(os.path.join(OUT, "ameca_comments_api.csv"), index=False, encoding="utf-8-sig")
log = {"method": "YouTube Data API v3 commentThreads.list",
       "params": {"part": "snippet", "order": "relevance", "textFormat": "html",
                  "maxResults": 100},
       "video_id": VIDEO_ID, "cap": CAP, "n_comments": len(df), "api_calls": n_calls,
       "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
json.dump(log, open(os.path.join(OUT, "ameca_api_collection_log.json"), "w"), indent=1)
print(json.dumps(log, indent=1))
