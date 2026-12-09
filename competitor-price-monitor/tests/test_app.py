import importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("demo", Path(__file__).parents[1] / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

def test_changes(tmp_path):
    source = tmp_path / "prices.csv"
    db = tmp_path / "prices.db"
    source.write_text("sku,price\nA1,10\n")
    assert app.monitor(source,db) == []
    source.write_text("sku,price\nA1,12\n")
    assert app.monitor(source,db) == [("A1","10.00","12.00")]
    assert app.monitor(source,db) == []
