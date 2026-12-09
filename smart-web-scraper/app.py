import argparse, csv
from pathlib import Path
from bs4 import BeautifulSoup

def extract(html):
    soup = BeautifulSoup(html, 'html.parser')
    return [(x.select_one('.name').get_text(strip=True), x.select_one('.price').get_text(strip=True)) for x in soup.select('.product') if x.select_one('.name') and x.select_one('.price')]

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('html'); p.add_argument('output'); a=p.parse_args()
    with open(a.output, 'w', newline='', encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['name','price']); w.writerows(extract(Path(a.html).read_text(encoding='utf-8')))
