import csv, sqlite3, argparse
from decimal import Decimal

def monitor(source, db):
    changes=[]
    with open(source, newline='', encoding='utf-8') as f:
        rows=[(r['sku'], str(Decimal(r['price']).quantize(Decimal('0.01')))) for r in csv.DictReader(f)]
    with sqlite3.connect(db) as con:
        con.execute('CREATE TABLE IF NOT EXISTS prices (sku TEXT PRIMARY KEY, price TEXT)')
        for sku, price in rows:
            old=con.execute('SELECT price FROM prices WHERE sku=?',(sku,)).fetchone()
            if old and old[0]!=price: changes.append((sku,old[0],price))
            con.execute('INSERT INTO prices VALUES (?,?) ON CONFLICT(sku) DO UPDATE SET price=excluded.price',(sku,price))
    return changes

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('source'); p.add_argument('--db',default='prices.db'); a=p.parse_args()
    for change in monitor(a.source,a.db): print(*change,sep=' | ')
