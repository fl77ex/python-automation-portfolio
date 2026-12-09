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
