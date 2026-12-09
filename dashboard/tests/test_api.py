from fastapi.testclient import TestClient
from dashboard.app import app
client = TestClient(app)

def test_scrape():
    r = client.post("/scrape", files={"file":("a.html", '<div class="product"><b class="name">Item</b><b class="price">12</b></div>')})
    assert r.json() == {"products":[{"name":"Item","price":"12"}]}

def test_prices():
    r = client.post("/prices", files={"before":("a.csv","sku,price\nA,10\n"),"after":("b.csv","sku,price\nA,12\n")})
    assert r.json()["changes"] == [{"sku":"A","before":"10.00","after":"12.00"}]

def test_excel():
    r = client.post("/excel", files={"file":("a.csv","category,amount\nA,12\n")})
    assert r.status_code == 200 and r.content.startswith(b"PK")

def test_pipeline():
    r = client.post("/pipeline", files={"file":("a.jsonl",'{"id":"1","name":"Item"}\n')})
    assert r.json()["records"] == [["1","Item"]]
