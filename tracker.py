import os
import requests
import pandas as pd
from textblob import TextBlob
from datetime import datetime
from dotenv import load_dotenv

# Load the API key from .env
load_dotenv()
API_KEY = os.getenv("NEWS_API_KEY")


TOPIC = "artificial intelligence"

def fetch_headlines(topic):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": topic,
        "sortBy": "publishedAt",
        "language": "en",
        "pageSize": 20,
        "apiKey": API_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()

    if data.get("status") != "ok":
        print("Error fetching news:", data.get("message"))
        return []

    return data["articles"]

def analyze_sentiment(text):
    blob = TextBlob(text)
    # polarity ranges from -1 (very negative) to +1 (very positive)
    return blob.sentiment.polarity

def main():
    articles = fetch_headlines(TOPIC)
    if not articles:
        print("No articles found.")
        return

    rows = []
    timestamp = datetime.now().isoformat()

    for article in articles:
        title = article["title"]
        sentiment = analyze_sentiment(title)
        rows.append({
            "timestamp": timestamp,
            "topic": TOPIC,
            "headline": title,
            "sentiment": sentiment
        })

    new_data = pd.DataFrame(rows)

    # Append to existing CSV, or create it if it doesn't exist
    file_path = "/Users/tanishkakumra/projects/news_sentiment_tracker/sentiment_data.csv"
    if os.path.exists(file_path):
        existing_data = pd.read_csv(file_path)
        combined = pd.concat([existing_data, new_data], ignore_index=True)
    else:
        combined = new_data

    combined.to_csv(file_path, index=False)
    print(f"Saved {len(new_data)} headlines for topic '{TOPIC}' at {timestamp}")
    print(f"Average sentiment this run: {new_data['sentiment'].mean():.3f}")

if __name__ == "__main__":
    main()