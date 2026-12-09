import os
import sqlite3
import json
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from openai import OpenAI
from app import classify

app=FastAPI(title="AI Automation Studio")
def db():
    con=sqlite3.connect(os.getenv("REVIEW_DB","studio.db"))
    con.execute("CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY, payload TEXT NOT NULL, decision TEXT NOT NULL DEFAULT 'pending')")
    return con

class Request(BaseModel):
    message:str=Field(min_length=1,max_length=10000)

class Decision(BaseModel):
    decision:str

@app.get("/",response_class=HTMLResponse)
def home():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/jobs")
def create(request:Request):
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(503,"Configure OPENAI_API_KEY on the server")
    try:
        ticket=classify(OpenAI(timeout=30,max_retries=2),os.getenv("OPENAI_MODEL","gpt-4.1-mini"),request.message)
    except Exception as exc:
        raise HTTPException(502,"AI request failed; check model and API configuration") from exc
    payload=ticket.model_dump()
    with db() as con:
        job=con.execute("INSERT INTO jobs(payload) VALUES (?)",(json.dumps(payload),)).lastrowid
    return {"id":job,"decision":"pending",**payload}

@app.get("/jobs")
def jobs():
    with db() as con:
        return [{"id":i,"decision":d,**json.loads(p)} for i,p,d in con.execute("SELECT id,payload,decision FROM jobs ORDER BY id DESC LIMIT 100")]

@app.post("/jobs/{job}/decision")
def decide(job:int,request:Decision):
    if request.decision not in ("approved","rejected"):
        raise HTTPException(422,"Invalid decision")
    with db() as con:
        changed=con.execute("UPDATE jobs SET decision=? WHERE id=? AND decision='pending'",(request.decision,job)).rowcount
    if not changed:
        raise HTTPException(409,"Job missing or already reviewed")
    return {"id":job,"decision":request.decision}

from fastapi import UploadFile, File
import knowledge

def knowledge_path():
    return os.getenv("KNOWLEDGE_DB","knowledge.db")

@app.post("/documents")
def documents(file:UploadFile=File(...)):
    data=file.file.read(5000001)
    if len(data)>5000000:
        raise HTTPException(413,"Maximum document size: 5 MB")
    name=Path(file.filename or "document").name
    try:
        count=knowledge.ingest(knowledge_path(),name,knowledge.extract(data,name))
    except Exception as exc:
        raise HTTPException(422,"Could not extract document text") from exc
    return {"source":name,"chunks":count}

@app.post("/knowledge/search")
def search(request:Request):
    return {"sources":knowledge.search(knowledge_path(),request.message)}

@app.post("/knowledge/ask")
def ask(request:Request):
    hits=knowledge.search(knowledge_path(),request.message)
    if not hits:
        return {"answer":"No relevant passages found.","sources":[]}
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(503,"Configure OPENAI_API_KEY")
    try:
        return knowledge.answer(OpenAI(timeout=30,max_retries=2),os.getenv("OPENAI_MODEL","gpt-4.1-mini"),request.message,hits)
    except Exception as exc:
        raise HTTPException(502,"AI request failed") from exc
