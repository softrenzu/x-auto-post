#!/usr/bin/env python3
import os
import json
import datetime
import requests
from requests_oauthlib import OAuth1

BLOG_JSON = "/var/www/ushigome-yanagicho/blog.json"
SITE_URL = "https://ushigome-yanagicho.rentalstudio-adorea.com/"

auth = OAuth1(
    os.environ["X_API_KEY"],
    os.environ["X_API_SECRET"],
    os.environ["X_ACCESS_TOKEN"],
    os.environ["X_ACCESS_TOKEN_SECRET"],
    signature_type="AUTH_HEADER",
)

def get_latest_post_text() -> str:
    with open(BLOG_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not data:
        return "新しい投稿はまだありません。"

    latest = data[0]
    text = latest.get("text", "").replace("###", "").strip()
    text = text.replace("\\n", "\n")

    title = ""
    body = text

    if text.startswith("★:"):
        lines = text.splitlines()
        title = lines[0].replace("★:", "").strip()
        body = "\n".join(lines[1:]).strip()

    body = body.replace("\n", " ").strip()
    sentences = body.split("。")
    summary = "。".join(sentences[:1]).strip()

    if title:
        tweet = f"{title}\n\n{summary}。\n{SITE_URL}"
    else:
        tweet = f"{summary}。\n{SITE_URL}"

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    tweet = f"{tweet}\n({now})"

    if len(tweet) > 280:
        tweet = tweet[:277] + "..."

    return tweet

def main():
    tweet_text = get_latest_post_text()

    print("===== 実際に投稿するテキスト =====")
    print(tweet_text)
    print("================================")

    url = "https://api.x.com/2/tweets"
    payload = {"text": tweet_text}
    r = requests.post(url, json=payload, auth=auth)

    print(r.status_code)
    print(r.text)

if __name__ == "__main__":
    main()
