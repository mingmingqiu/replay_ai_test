# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# === API CONFIG ===
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-4.1"   # good, cheap, fast

# === SCRAPING CONFIG ===
NEWS_SOURCES = [
    "https://www.bbc.co.uk/news/technology",
    "https://www.gov.uk/search/news-and-communications"
]

TOPIC_KEYWORDS = ["AI", "artificial intelligence", "technology", "regulation"]

# === STORAGE PATHS ===
ARTICLES_DIR = "outputs/articles/"
REPORTS_DIR = "outputs/reports/"
os.makedirs(ARTICLES_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)
