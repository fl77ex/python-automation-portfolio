import os
import time
from fastapi import FastAPI, Response
from pydantic import BaseModel

app=FastAPI(title="Deployment Demo",version="1.1.0")
started=time.monotonic()

class Payload(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/")
def index():
    return {"service":"portfolio-demo"}

@app.get("/ready")
def ready():
    return {"status":"ready","version":app.version}

@app.get("/metrics",response_class=Response)
def metrics():
    return Response(f"# TYPE service_uptime_seconds gauge\nservice_uptime_seconds {time.monotonic()-started:.3f}\n",media_type="text/plain")

@app.post("/echo")
def echo(payload:Payload):
    return payload
