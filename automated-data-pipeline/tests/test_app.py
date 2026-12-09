import importlib.util
import sqlite3
import json
from pathlib import Path
spec = importlib.util.spec_from_file_location("demo", Path(__file__).parents[1] / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

def test_ingest(tmp_path):
    source, db, rejects = [tmp_path / name for name in ("input.jsonl","data.db","rejects.jsonl")]
    source.write_text('{"id":"1","name":"First"}\n{"id":"1","name":"Updated"}\n{"id":"2"}\n')
    assert app.ingest(source,db,rejects) == 2
    with sqlite3.connect(db) as con:
        assert con.execute("SELECT * FROM records").fetchall() == [("1","Updated")]
    assert json.loads(rejects.read_text())["line"] == 3
