import json, sqlite3, argparse

def ingest(source, db, rejects):
    accepted=0
    with sqlite3.connect(db) as con, open(source,encoding='utf-8') as f, open(rejects,'w',encoding='utf-8') as bad:
        con.execute('CREATE TABLE IF NOT EXISTS records (id TEXT PRIMARY KEY, name TEXT NOT NULL)')
        for n,line in enumerate(f,1):
            try:
                r=json.loads(line)
                if not isinstance(r,dict) or not all(isinstance(r.get(k),str) and r[k].strip() for k in ('id','name')): raise ValueError('invalid id/name')
                con.execute('INSERT INTO records VALUES (?,?) ON CONFLICT(id) DO UPDATE SET name=excluded.name',(r['id'].strip(),r['name'].strip())); accepted+=1
            except (ValueError,TypeError) as e: bad.write(json.dumps({'line':n,'error':str(e)})+'\n')
    return accepted

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('source'); p.add_argument('--db',default='records.db'); p.add_argument('--rejects',default='rejects.jsonl'); a=p.parse_args(); print('Accepted:',ingest(a.source,a.db,a.rejects))
