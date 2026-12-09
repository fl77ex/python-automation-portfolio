import argparse
import csv
import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from bs4 import BeautifulSoup

def extract(html, product=".product", name=".name", price=".price"):
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for item in soup.select(product):
        title, amount = item.select_one(name), item.select_one(price)
        if title and amount:
            rows.append((title.get_text(" ", strip=True), amount.get_text(" ", strip=True)))
    return rows

def crawl(url, selectors, pages=1):
    import requests
    from urllib.robotparser import RobotFileParser
    from time import sleep
    origin = urlsplit(url)
    if origin.scheme not in ("http", "https") or not origin.hostname:
        raise ValueError("Expected HTTP(S) URL")
    agent = "PortfolioScraper/1.0"
    robots = RobotFileParser(urljoin(url, "/robots.txt"))
    robots.read()
    seen = set()
    with requests.Session() as session:
        session.headers["User-Agent"] = agent
        for _ in range(pages):
            if url in seen or not robots.can_fetch(agent, url):
                break
            seen.add(url)
            response = session.get(url, timeout=15, allow_redirects=False)
            response.raise_for_status()
            if response.status_code != 200:
                raise ValueError("Unexpected HTTP response")
            yield from extract(response.text, **selectors)
            next_link = BeautifulSoup(response.text, "html.parser").select_one('a[rel="next"]')
            if not next_link or not next_link.get("href"):
                break
            url = urljoin(url, next_link["href"])
            if urlsplit(url).netloc != origin.netloc or urlsplit(url).scheme != origin.scheme:
                break
            sleep(max(1, robots.crawl_delay(agent) or 1))

def main():
    p = argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("output")
    p.add_argument("--url", action="store_true")
    p.add_argument("--pages", type=int, default=1, choices=range(1, 21))
    for key in ("product", "name", "price"):
        p.add_argument("--"+key, default="."+key)
    a = p.parse_args()
    selectors = {k:getattr(a,k) for k in ("product","name","price")}
    rows = list(dict.fromkeys(crawl(a.source,selectors,a.pages) if a.url else extract(Path(a.source).read_text(encoding="utf-8"),**selectors)))
    if a.output.endswith(".json"):
        Path(a.output).write_text(json.dumps([{"name":n,"price":v} for n,v in rows],ensure_ascii=False,indent=2),encoding="utf-8")
    else:
        with open(a.output,"w",newline="",encoding="utf-8") as f:
            writer=csv.writer(f)
            writer.writerow(["name","price"])
            writer.writerows(rows)

if __name__ == "__main__":
    main()
