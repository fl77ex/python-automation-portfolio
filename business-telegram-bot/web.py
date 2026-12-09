import os
import secrets
import sqlite3
import csv
import io
from pathlib import Path
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.responses import HTMLResponse, Response
from app import tickets, db_path, close_ticket

app=FastAPI(title="Business Helpdesk")
security=HTTPBasic()
def authorize(credentials:HTTPBasicCredentials=Depends(security)):
    password=os.getenv("HELPDESK_PASSWORD")
    if not password:
        raise HTTPException(503,"Configure HELPDESK_PASSWORD")
    if not (secrets.compare_digest(credentials.username.encode(),b"admin") and secrets.compare_digest(credentials.password.encode(),password.encode())):
        raise HTTPException(401,"Invalid credentials",headers={"WWW-Authenticate":"Basic"})

def query(status="all",limit=100,offset=0):
    tickets(db_path())
    with sqlite3.connect(db_path()) as con:
        con.row_factory=sqlite3.Row
        return [dict(row) for row in con.execute("SELECT id,user_id,message,status,created_at FROM tickets WHERE (?='all' OR status=?) ORDER BY id DESC LIMIT ? OFFSET ?",(status,status,limit,offset))]

@app.get("/",response_class=HTMLResponse,dependencies=[Depends(authorize)])
def home():
    return Path(__file__).with_name("index.html").read_text()

@app.get("/api/tickets",dependencies=[Depends(authorize)])
def listing(status:str="all",offset:int=0):
    if status not in ("all","open","closed") or offset<0:
        raise HTTPException(422,"Invalid filter")
    return query(status,100,offset)

@app.get("/api/stats",dependencies=[Depends(authorize)])
def stats():
    tickets(db_path())
    with sqlite3.connect(db_path()) as con:
        total,clients,opened=con.execute("SELECT COUNT(*),COUNT(DISTINCT user_id),COALESCE(SUM(status='open'),0) FROM tickets").fetchone()
    return {"total":total,"clients":clients,"open":opened,"closed":total-opened}

@app.post("/api/tickets/{ticket}/close",dependencies=[Depends(authorize)])
def close(ticket:int):
    tickets(db_path())
    if not close_ticket(db_path(),ticket):
        raise HTTPException(409,"Ticket missing or already closed")
    return {"status":"closed"}

@app.get("/api/export",dependencies=[Depends(authorize)])
def export():
    output=io.StringIO()
    writer=csv.writer(output)
    writer.writerow(["id","user_id","message","status","created_at"])
    for row in query(limit=10000):
        values=list(row.values())
        values=[("'"+v if isinstance(v,str) and v.lstrip().startswith(("=","+","-","@")) else v) for v in values]
        writer.writerow(values)
    return Response(output.getvalue(),media_type="text/csv",headers={"Content-Disposition":"attachment; filename=tickets.csv"})
