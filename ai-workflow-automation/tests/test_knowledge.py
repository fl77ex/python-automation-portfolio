import importlib.util
from pathlib import Path
from unittest.mock import Mock
from types import SimpleNamespace
spec=importlib.util.spec_from_file_location("knowledge_demo",Path(__file__).parents[1]/"knowledge.py")
k=importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)

def test_retrieval(tmp_path):
    db=tmp_path/"knowledge.db"
    assert k.ingest(db,"policy.txt",k.extract(b"Refunds are available within thirty days.","policy.txt"))==1
    k.ingest(db,"shipping.txt",[(1,"Shipping takes five days")])
    hits=k.search(db,"refunds")
    assert hits[0]["source"]=="policy.txt"
    assert k.search(db,"unrelated")==[]
    client=Mock()
    client.responses.create.return_value=SimpleNamespace(output_text="Thirty days.")
    assert k.answer(client,"test","refunds?",hits)["sources"]==hits
    assert k.answer(client,"test","unknown",[])["sources"]==[]
