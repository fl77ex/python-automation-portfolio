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


def test_ticket_lifecycle(tmp_path, monkeypatch):
    db=tmp_path/"tickets.db"
    first=app.save(10,"First",db)
    second=app.save(20,"Second",db)
    assert app.tickets(db,10)==[(first,"open","First")]
    assert app.close_ticket(db,first)==1
    assert app.close_ticket(db,first)==0
    assert app.tickets(db,20)==[(second,"open","Second")]
    monkeypatch.setenv("ADMIN_IDS","10, 30")
    assert app.admin(10) and not app.admin(20)
