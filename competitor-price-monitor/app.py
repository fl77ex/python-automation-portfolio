import argparse
import csv
import sqlite3
from decimal import Decimal
from datetime import datetime, timezone

def monitor(source, db):
    changes=[]
    rows={}
    with open(source,newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f)
        if not {"sku","price"}.issubset(reader.fieldnames or []):
            raise ValueError("Required columns: sku, price")
        for r in reader:
            sku=r["sku"].strip()
            value=Decimal(r["price"])
            if not sku or sku in rows or not value.is_finite() or value < 0:
                raise ValueError("Invalid or duplicate SKU/price")
            rows[sku]=str(value.quantize(Decimal("0.01")))
    stamp=datetime.now(timezone.utc).isoformat()
    with sqlite3.connect(db) as con:
        con.execute("CREATE TABLE IF NOT EXISTS prices (sku TEXT PRIMARY KEY, price TEXT)")
        con.execute("CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY, sku TEXT, previous TEXT, price TEXT, observed_at TEXT)")
        for sku,price in rows.items():
            old=con.execute("SELECT price FROM prices WHERE sku=?",(sku,)).fetchone()
            if old and old[0]!=price:
                changes.append((sku,old[0],price))
            if not old or old[0]!=price:
                con.execute("INSERT INTO history(sku,previous,price,observed_at) VALUES(?,?,?,?)",(sku,old[0] if old else None,price,stamp))
            con.execute("INSERT INTO prices VALUES (?,?) ON CONFLICT(sku) DO UPDATE SET price=excluded.price",(sku,price))
    return changes

def export_history(db, output):
    with sqlite3.connect(db) as con, open(output,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow(["sku","previous","price","observed_at"])
        w.writerows(con.execute("SELECT sku,previous,price,observed_at FROM history ORDER BY id"))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("--db",default="prices.db")
    p.add_argument("--history")
    p.add_argument("--threshold",type=Decimal,default=Decimal("0"))
    a=p.parse_args()
    for sku,old,new in monitor(a.source,a.db):
        delta=abs(Decimal(new)-Decimal(old))
        if delta>=a.threshold:
            print(f"{sku}: {old} -> {new}")
    if a.history:
        export_history(a.db,a.history)
