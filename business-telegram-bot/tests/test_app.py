import importlib.util
import sqlite3
from pathlib import Path
spec = importlib.util.spec_from_file_location("demo", Path(__file__).parents[1] / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

def test_save(tmp_path):
    db = tmp_path / "leads.db"
    app.save(123, "Request", db)
    with sqlite3.connect(db) as con:
        assert con.execute("SELECT user_id,message FROM leads").fetchall() == [(123,"Request")]
