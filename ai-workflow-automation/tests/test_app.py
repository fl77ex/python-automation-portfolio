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
