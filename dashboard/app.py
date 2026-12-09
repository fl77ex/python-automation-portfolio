from pathlib import Path
import importlib.util
import tempfile
import json
import sqlite3
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse, Response

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="Python Automation Portfolio")

def load(project):
    spec = importlib.util.spec_from_file_location(project, ROOT / project / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

async def save(upload, path):
    data = await upload.read(2_000_001)
    if len(data) > 2_000_000:
        raise HTTPException(413, "Maximum upload size: 2 MB")
    path.write_bytes(data)

@app.get("/", response_class=HTMLResponse)
def home():
    return (Path(__file__).parent / "index.html").read_text(encoding="utf-8")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/scrape")
async def scrape(file: UploadFile = File(...)):
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "input.html"
        await save(file, source)
        try:
            rows = load("smart-web-scraper").extract(source.read_text(encoding="utf-8"))
            return {"products": [{"name": n, "price": p} for n,p in rows]}
        except UnicodeError as exc:
            raise HTTPException(422, "Expected UTF-8 HTML") from exc

@app.post("/prices")
async def prices(before: UploadFile = File(...), after: UploadFile = File(...)):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        await save(before, root/"before.csv")
        await save(after, root/"after.csv")
        monitor = load("competitor-price-monitor").monitor
        try:
            monitor(root/"before.csv", root/"prices.db")
            changes = monitor(root/"after.csv", root/"prices.db")
            return {"changes": [{"sku": s, "before": b, "after": a} for s,b,a in changes]}
        except (ValueError, KeyError, ArithmeticError) as exc:
            raise HTTPException(422, "Expected CSV with sku and price columns") from exc

@app.post("/excel")
async def excel(file: UploadFile = File(...)):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        await save(file, root/"sales.csv")
        try:
            load("excel-report-automation").report(root/"sales.csv", root/"report.xlsx")
        except (ValueError, KeyError, ArithmeticError) as exc:
            raise HTTPException(422, "Expected CSV with category and amount columns") from exc
        return Response((root/"report.xlsx").read_bytes(), media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": 'attachment; filename="report.xlsx"'})

@app.post("/pipeline")
async def pipeline(file: UploadFile = File(...)):
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        await save(file, root/"input.jsonl")
        try:
            count = load("automated-data-pipeline").ingest(root/"input.jsonl", root/"data.db", root/"rejects.jsonl")
            with sqlite3.connect(root/"data.db") as con:
                rows = con.execute("SELECT id,name FROM records ORDER BY id").fetchall()
            return {"accepted": count, "records": rows, "rejected": [json.loads(line) for line in (root/"rejects.jsonl").read_text().splitlines()]}
        except UnicodeError as exc:
            raise HTTPException(422, "Expected UTF-8 JSONL") from exc
