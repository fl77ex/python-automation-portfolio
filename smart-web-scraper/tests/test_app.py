import importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("demo", Path(__file__).parents[1] / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

def test_extract():
    assert app.extract('<div class="product"><b class="name"> Item </b><b class="price">12</b></div>') == [("Item","12")]

def test_incomplete():
    assert app.extract('<div class="product"><b class="name">Item</b></div>') == []


def test_custom_selectors():
    html='<article><h2>Blue <em>shirt</em></h2><strong>20</strong></article>'
    assert app.extract(html,"article","h2","strong")==[("Blue shirt","20")]
