import importlib.util
import sys
from pathlib import Path
from fastapi.testclient import TestClient
from unittest.mock import Mock
def test_workflow(tmp_path,monkeypatch):
    root=Path(__file__).parents[1]
    monkeypatch.syspath_prepend(str(root))
    monkeypatch.setenv("REVIEW_DB",str(tmp_path/"db.sqlite"))
    monkeypatch.delenv("OPENAI_API_KEY",raising=False)
    spec=importlib.util.spec_from_file_location("studio_web",root/"web.py")
    web=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(web)
    client=TestClient(web.app)
    assert client.get("/").status_code==200
    monkeypatch.delenv("LOCAL_LLM_URL",raising=False)
    assert client.post("/jobs",json={"message":"refund"}).json()["mode"]=="rules"
    monkeypatch.setenv("OPENAI_API_KEY","test")
    monkeypatch.setattr(web,"OpenAI",Mock())
    monkeypatch.setattr(web,"classify",lambda *a: Mock(model_dump=lambda:{"category":"technical","priority":"normal","summary":"Test","draft_reply":"Reply"}))
    result=client.post("/jobs",json={"message":"test"})
    assert result.status_code==200
    job=result.json()["id"]
    assert client.get("/jobs").json()[0]["decision"]=="pending"
    assert client.post(f"/jobs/{job}/decision",json={"decision":"approved"}).status_code==200
    assert client.post(f"/jobs/{job}/decision",json={"decision":"rejected"}).status_code==409
