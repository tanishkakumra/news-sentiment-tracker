# LIVE NEWS SENTIMENT TRACKER
A Python tool that classifies live news into positive or negative news on specific topics by automatically pulling fresh headlines every hour and tracking sentiment over time

## TECH STACK
- **os** — checks for and reads the existing CSV file, and reads environment variables
- **requests** — calls the NewsAPI to fetch live headlines
- **python-dotenv** — loads the API key safely from a local `.env` file instead of hardcoding it
- **textblob** — scores each headline's sentiment (-1 negative to +1 positive)
- **datetime** — timestamps each batch of headlines when they're saved
- **pandas** — stores and appends headline data to a growing CSV file
- **matplotlib** — plots sentiment over time as a line chart
- **sys** — exits the program with a clear error message if the CSV is missing or malformed

## SETUP

1. Clone the repo and create a virtual environment:
```bash
   python3 -m venv venv
   source venv/bin/activate
```
2. Install dependencies:
```bash
   pip install requests pandas matplotlib textblob python-dotenv
   python3 -m textblob.download_corpora
```
3. Get a free API key from [newsapi.org](https://newsapi.org/register), then create a `.env` file in the project root:  NEWS_API_KEY=your_key_here

4. Set your topic in `tracker.py`:
```python
   TOPIC = "artificial intelligence"
```

## RUNNING IT

**Manually**, one pull at a time:
```bash
python3 tracker.py
```
**Automatically**, every hour, using `cron`:
```bash
crontab -e
```
Add this line (using your own absolute paths):
```
0 * * * * /path/to/venv/bin/python3 /path/to/tracker.py >> /path/to/cron_log.txt 2>&1
```

> **Note:** `cron` only runs while the machine is awake ,a scheduled run is silently skipped if the machine is asleep at that moment.On macOS, `cron` also needs to be manually added under **System Settings → Privacy & Security → Full Disk Access** for it to actually execute

To view the chart at any time:
```bash
python3 visualize.py
```
## LIMITATIONS

- **Sentiment scoring is word-based, not meaning-based.**
 TextBlob works by counting positive/negative words in a sentence it doesn't understand sarcasm, mixedsentiment headlines (e.g. "Stocks rise despite recession warnings"), or context-dependent words. A more accurate version would use a transformer-based model that understands meaning, not just word counts

- **A handful of data points isn't a real trend.** 
Early in the project, a topic with only 1-2 runs showed what looked like a "trend" on the chart, but with so few points, that's mostly just noise from whichever headlines happened to publish in that window not a real shift in sentiment. Meaningful trend analysis needs many runs spread across hours/days.

- **`cron` automation isn't fully reliable on a laptop.** `cron` only runs while the machine is awake if the laptop is asleep at a scheduled hour, that run is silently skipped rather than queued or delayed. This was confirmed directly during development, when several scheduled runs were missed because the laptop had gone to sleep.

## FUTURE IMPROVEMENTS

- Swap TextBlob for a transformer-based sentiment model (e.g. via HuggingFace) for better accuracy on sarcasm and mixed-sentiment headlines
- Let the cron job auto-restart missed runs, or move automation to a cloud server that doesn't sleep (e.g. a free-tier cloud VM)
- Compare sentiment across multiple topics in the same run
- Add a rolling average to the chart to smooth out hour-to-hour noise