import importlib.util
from pathlib import Path
from fastapi.testclient import TestClient
spec=importlib.util.spec_from_file_location("video_web",Path(__file__).parents[1]/"web.py")
web=importlib.util.module_from_spec(spec)
spec.loader.exec_module(web)

def test_invalid_video():
    client=TestClient(web.app)
    assert client.post("/video",files={"file":("invalid.mp4",b"invalid")}).status_code==422
    assert client.post("/video",files={"file":("invalid.mp4",b"invalid")},data={"confidence":"2"}).status_code==422
