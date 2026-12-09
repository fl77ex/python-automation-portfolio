import argparse
import json
import sqlite3
from pathlib import Path

def import_results(source,db):
    with sqlite3.connect(db) as con, open(source,encoding="utf-8") as f:
        con.execute("CREATE TABLE IF NOT EXISTS review (id TEXT PRIMARY KEY, payload TEXT NOT NULL, decision TEXT NOT NULL DEFAULT 'pending')")
        for line in f:
            row=json.loads(line)
            if row.get("status")=="needs_review":
                con.execute("INSERT OR IGNORE INTO review(id,payload) VALUES (?,?)",(str(row["id"]),json.dumps(row,ensure_ascii=False)))

def decide(db,ticket,decision):
    with sqlite3.connect(db) as con:
        return con.execute("UPDATE review SET decision=? WHERE id=? AND decision='pending'",(decision,ticket)).rowcount

def list_pending(db):
    with sqlite3.connect(db) as con:
        return [json.loads(row[0]) for row in con.execute("SELECT payload FROM review WHERE decision='pending' ORDER BY id")]

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--db",default="review.db")
    sub=p.add_subparsers(dest="command",required=True)
    imp=sub.add_parser("import")
    imp.add_argument("source",type=Path)
    sub.add_parser("pending")
    dec=sub.add_parser("decide")
    dec.add_argument("id")
    dec.add_argument("decision",choices=["approved","rejected"])
    a=p.parse_args()
    if a.command=="import":
        import_results(a.source,a.db)
    elif a.command=="pending":
        print(json.dumps(list_pending(a.db),ensure_ascii=False,indent=2))
    else:
        print("Updated:",decide(a.db,a.id,a.decision))
