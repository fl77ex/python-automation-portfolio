import sys
from pathlib import Path
from fastapi.testclient import TestClient

def test_dashboard(tmp_path,monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).parents[1]))
    import web
    from app import save
    db=str(tmp_path/"tickets.db")
    monkeypatch.setenv("BOT_DB",db)
    monkeypatch.setenv("HELPDESK_PASSWORD","test-secret")
    ticket=save(123,"=1+1",db)
    client=TestClient(web.app)
    assert client.get("/api/stats").status_code==401
    auth=("admin","test-secret")
    assert client.get("/api/stats",auth=auth).json()["open"]==1
    assert client.post(f"/api/tickets/{ticket}/close",auth=auth).status_code==200
    assert client.get("/api/stats",auth=auth).json()["closed"]==1
    assert "'=1+1" in client.get("/api/export",auth=auth).text
