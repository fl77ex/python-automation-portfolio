# Configurable Web Scraper

Extract products from local HTML or authorized public websites. Supports configurable CSS selectors, same-origin pagination via rel=next, robots.txt checks, request timeout, crawl delay, deduplication and CSV/JSON export.

Install: `pip install -r requirements.txt`.

Local demo: `python app.py sample.html products.csv`.

Website mode: `python app.py https://example.com/catalog products.json --url --pages 3 --product .product --name .name --price .price` (replace example with an authorized site and matching selectors). No browser JavaScript execution or authentication. Use only as a trusted local CLI, not an unrestricted public URL-fetching service.
