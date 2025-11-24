# collector.py
import os
import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timezone
from config import NEWS_SOURCES, TOPIC_KEYWORDS, ARTICLES_DIR

os.makedirs(ARTICLES_DIR, exist_ok=True)

def fetch_page(url):
    try:
        response = requests.get(url, timeout=10)
        content = response.text

        # Detect XML by first characters or doctype
        if content.lstrip().startswith("<?xml"):
            return BeautifulSoup(content, "xml")  # XML parser
        else:
            return BeautifulSoup(content, "html.parser")
    except Exception as e:
        print("Error fetching:", url, e)
        return None

def extract_article_links(soup, source_url):
    """Find article links on the source page."""
    links = []
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith("/"):
            href = "https://www.bbc.co.uk" + href if "bbc" in source_url else "https://www.gov.uk" + href
        if "news" in href or "technology" in href:
            links.append(href)
    return list(set(links))

def extract_article_text(url):
    soup = fetch_page(url)
    if not soup:
        return None
    
    paragraphs = soup.find_all("p")
    text = "\n".join(p.get_text() for p in paragraphs)
    return text

def filter_relevant(text):
    text_lower = text.lower()
    return any(k.lower() in text_lower for k in TOPIC_KEYWORDS)

def collect_articles():
    """Main function to scrape all sources."""
    articles = []

    for source in NEWS_SOURCES:
        soup = fetch_page(source)
        if not soup:
            continue
        
        links = extract_article_links(soup, source)
        
        for link in links[:5]:  # limit for safety
            text = extract_article_text(link)
            if text and filter_relevant(text):
                articles.append({
                    "url": link,
                    "source": source,
                    "timestamp": datetime.utcnow().isoformat(),
                    "text": text
                })

    # Save
    filename = ARTICLES_DIR + datetime.now(timezone.utc).strftime("%Y%m%d_%H") + ".json"
    with open(filename, "w") as f:
        json.dump(articles, f, indent=2)

    return articles
