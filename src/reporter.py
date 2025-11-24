# reporter.py
import os
import json
from datetime import datetime, timezone
from config import ARTICLES_DIR, REPORTS_DIR
from summarizer import summarize_text

os.makedirs(REPORTS_DIR, exist_ok=True)

def load_latest_articles():
    """Load the newest articles JSON file."""
    files = sorted(os.listdir(ARTICLES_DIR))
    if not files:
        return []
    with open(ARTICLES_DIR + files[-1]) as f:
        return json.load(f)

def generate_report():
    """Main function to generate an hourly report."""
    articles = load_latest_articles()
    if not articles:
        print("No articles found for this hour.")
        return None

    # Concatenate all text
    combined_text = "\n\n".join(a["text"] for a in articles)

    summary_json = summarize_text(combined_text)

    filename = REPORTS_DIR + datetime.now(timezone.utc).strftime("%Y%m%d_%H") + ".json"
    with open(filename, "w") as f:
        f.write(summary_json)

    print("Report generated:", filename)
    return filename

