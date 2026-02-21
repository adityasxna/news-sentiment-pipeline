import requests
import time
import os
from kafka import KafkaProducer
from dotenv import load_dotenv
import json
from datetime import datetime

# Load API Key from .env
load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# Kafka Setup
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

# Track previously seen article URLs
seen_urls = set()

def fetch_and_send():
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": "stocks",
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 10,  # Fetch last 10 articles
        "apiKey": NEWS_API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        articles = response.json().get("articles", [])

        if not articles:
            print("🔍 No new articles found.")
            return

        print(f"🔄 Fetched {len(articles)} articles.")

        for article in articles:
            url = article.get("url")
            title = article.get("title")

            if not url or url in seen_urls:
                print(f"⏩ Skipping duplicate: {title}")
                continue

            seen_urls.add(url)

            data = {
                "title": title,
                "description": article.get("description"),
                "url": url,
                "source": article.get("source", {}).get("name"),
                "publishedAt": article.get("publishedAt")
            }

            producer.send("news-topic", value=data)
            print(f"✅ Sent: {data['title']}")

        producer.flush()

    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    while True:
        fetch_and_send()
        time.sleep(60)  # Wait 1 minute before next fetch
