import importlib.util
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
import pytest
from pydantic import ValidationError
spec = importlib.util.spec_from_file_location("demo", Path(__file__).parents[1] / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

def test_classify():
    client = Mock()
    ticket = app.Ticket(category="technical",priority="normal",summary="Login issue",draft_reply="Please reset your password.")
    client.responses.parse.return_value = SimpleNamespace(output_parsed=ticket)
    assert app.classify(client,"test-model","Cannot login") == ticket
    assert client.responses.parse.call_args.kwargs["store"] is False

def test_invalid_category():
    with pytest.raises(ValidationError):
        app.Ticket(category="invalid",priority="normal",summary="x",draft_reply="x")


def test_review_lifecycle(tmp_path):
    import json
    review_spec=importlib.util.spec_from_file_location("review",Path(__file__).parents[1]/"review.py")
    review=importlib.util.module_from_spec(review_spec)
    review_spec.loader.exec_module(review)
    source=tmp_path/"results.jsonl"
    db=tmp_path/"review.db"
    source.write_text(json.dumps({"id":"a","status":"needs_review"})+"\n")
    review.import_results(source,db)
    assert len(review.list_pending(db))==1
    assert review.decide(db,"a","approved")==1
    review.import_results(source,db)
    assert review.list_pending(db)==[]
