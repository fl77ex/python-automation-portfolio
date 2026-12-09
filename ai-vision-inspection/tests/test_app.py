import importlib.util
from pathlib import Path
import pytest
spec = importlib.util.spec_from_file_location("demo", Path(__file__).parents[1] / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

def test_missing_image(tmp_path):
    with pytest.raises(ValueError):
        app.inspect(tmp_path/"missing.jpg",tmp_path/"out","unused.pt",0.4)
