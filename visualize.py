import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import sys

# Load data safely
try:
    df = pd.read_csv("sentiment_data.csv")
except FileNotFoundError:
    sys.exit("Error: sentiment_data.csv not found.")

required_cols = {"timestamp", "topic", "sentiment"}
missing = required_cols - set(df.columns)
if missing:
    sys.exit(f"Error: CSV is missing columns: {missing}")

df["timestamp"] = pd.to_datetime(df["timestamp"])

grouped = df.groupby(["timestamp", "topic"])["sentiment"].mean().reset_index()

all_topics = sorted(df["topic"].unique())
color_map = {topic: cm.tab10(i % 10) for i, topic in enumerate(all_topics)}

plt.figure(figsize=(10, 5))
for topic in all_topics:
    topic_data = grouped[grouped["topic"] == topic]
    plt.plot(topic_data["timestamp"], topic_data["sentiment"],
              marker="o", label=topic, color=color_map[topic])

plt.axhline(0, color="gray", linestyle="--", linewidth=0.8)
plt.title("News Sentiment Over Time")
plt.xlabel("Time")
plt.ylabel("Average Sentiment (-1 = negative, +1 = positive)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sentiment_chart.png")
print("Chart saved as sentiment_chart.png")


    #plt.show()