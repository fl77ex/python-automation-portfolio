import importlib.util
from pathlib import Path
from fastapi.testclient import TestClient
spec=importlib.util.spec_from_file_location("vision_web",Path(__file__).parents[1]/"web.py")
web=importlib.util.module_from_spec(spec)
spec.loader.exec_module(web)

def test_web(monkeypatch):
    monkeypatch.setattr(web,"infer",lambda data,confidence: {"detections":[],"counts":{},"image":"demo"})
    client=TestClient(web.app)
    assert client.get("/").status_code==200
    assert client.post("/detect",files={"file":("a.jpg",b"demo")},data={"confidence":".4"}).json()["counts"]=={}
    assert client.post("/detect",files={"file":("a.jpg",b"demo")},data={"confidence":"2"}).status_code==422
