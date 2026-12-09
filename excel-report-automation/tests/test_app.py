import importlib.util
from pathlib import Path
from openpyxl import load_workbook
spec = importlib.util.spec_from_file_location("demo", Path(__file__).parents[1] / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

def test_report(tmp_path):
    source = tmp_path / "sales.csv"
    output = tmp_path / "report.xlsx"
    source.write_text("category,amount\nA,10\nA,5\nB,2\n")
    app.report(source,output)
    wb = load_workbook(output)
    assert list(wb["Summary"].values) == [("Category","Total"),("A",15),("B",2)]
    wb.close()
