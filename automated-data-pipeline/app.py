import argparse
import json
import sqlite3
from pathlib import Path

def ingest(source,db,rejects):
    if len({Path(p).resolve() for p in (source,db,rejects)})!=3:
        raise ValueError("Input, database and rejects must be different files")
    accepted=0
    with sqlite3.connect(db) as con, open(source,encoding="utf-8") as f, open(rejects,"w",encoding="utf-8") as bad:
        con.execute("CREATE TABLE IF NOT EXISTS records (id TEXT PRIMARY KEY, name TEXT NOT NULL)")
        con.execute("CREATE TABLE IF NOT EXISTS runs (id INTEGER PRIMARY KEY, accepted INTEGER, rejected INTEGER, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        rejected=0
        for n,line in enumerate(f,1):
            try:
                r=json.loads(line)
                if not isinstance(r,dict) or not all(isinstance(r.get(k),str) and r[k].strip() and len(r[k])<=1000 for k in ("id","name")):
                    raise ValueError("invalid id/name")
                con.execute("INSERT INTO records VALUES (?,?) ON CONFLICT(id) DO UPDATE SET name=excluded.name",(r["id"].strip(),r["name"].strip()))
                accepted+=1
            except (ValueError,TypeError) as e:
                rejected+=1
                bad.write(json.dumps({"line":n,"error":str(e)})+"\n")
        con.execute("INSERT INTO runs(accepted,rejected) VALUES (?,?)",(accepted,rejected))
    return accepted

def export(db,output):
    if Path(db).resolve()==Path(output).resolve():
        raise ValueError("Database and export must differ")
    with sqlite3.connect(db) as con, open(output,"w",encoding="utf-8") as f:
        for i,n in con.execute("SELECT id,name FROM records ORDER BY id"):
            f.write(json.dumps({"id":i,"name":n},ensure_ascii=False)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("--db",default="records.db")
    p.add_argument("--rejects",default="rejects.jsonl")
    p.add_argument("--export")
    a=p.parse_args()
    print("Accepted:",ingest(a.source,a.db,a.rejects))
    if a.export:
        export(a.db,a.export)
