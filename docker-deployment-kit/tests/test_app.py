import importlib.util
from pathlib import Path
from fastapi.testclient import TestClient
spec = importlib.util.spec_from_file_location("demo", Path(__file__).parents[1] / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

def test_health():
    client = TestClient(app.app)
    assert client.get("/health").json() == {"status":"ok"}
    assert client.get("/").status_code == 200


def test_operational_endpoints():
    client=TestClient(app.app)
    assert client.get("/ready").json()["status"]=="ready"
    assert "service_uptime_seconds" in client.get("/metrics").text
    assert client.post("/echo",json={"message":"hello"}).json()=={"message":"hello"}
    assert client.post("/echo",json={}).status_code==422
