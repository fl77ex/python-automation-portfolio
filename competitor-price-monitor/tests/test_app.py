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


def test_history_and_invalid_import(tmp_path):
    import pytest
    source=tmp_path/"prices.csv"
    db=tmp_path/"prices.db"
    out=tmp_path/"history.csv"
    source.write_text("sku,price\nA,10\n")
    app.monitor(source,db)
    source.write_text("sku,price\nA,12\n")
    app.monitor(source,db)
    source.write_text("sku,price\nA,13\nA,14\n")
    with pytest.raises(ValueError):
        app.monitor(source,db)
    app.export_history(db,out)
    assert len(out.read_text().splitlines())==3
    assert "A,10.00,12.00" in out.read_text()
