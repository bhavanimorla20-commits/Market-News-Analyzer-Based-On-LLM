import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (MarketNewsAnalyzer)"}

def get_latest_news(limit=10):
    """
    Very simple scraper for Moneycontrol market news list.
    Returns list of dicts: {'title':..., 'link':...}
    """
    url = "https://www.moneycontrol.com/news/business/"
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        r.raise_for_status()
        soup = BeautifulSoup(r.content, "lxml")
        items = []
        # generic find anchors with hrefs and meaningful text
        for a in soup.find_all("a", href=True):
            title = a.get_text(strip=True)
            href = a["href"]
            if title and href.startswith("http") and len(title) > 20:
                items.append({"title": title, "link": href})
            if len(items) >= limit:
                break
        return items
    except Exception:
        return []
