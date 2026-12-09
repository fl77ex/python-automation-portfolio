import argparse
import csv
from collections import defaultdict
from decimal import Decimal
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.chart import BarChart, Reference

def literal(cell,value):
    cell.value=value
    cell.data_type="s"

def report(source,output):
    totals=defaultdict(Decimal)
    records=[]
    with open(source,newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f)
        if not {"category","amount"}.issubset(reader.fieldnames or []):
            raise ValueError("Required columns: category, amount")
        for row in reader:
            category=row["category"].strip()
            amount=Decimal(row["amount"])
            if not category or not amount.is_finite():
                raise ValueError("Invalid category or amount")
            totals[category]+=amount
            records.append((category,amount))
    wb=Workbook()
    ws=wb.active
    ws.title="Summary"
    ws.append(["Category","Total"])
    for k,v in sorted(totals.items()):
        ws.append([None,float(v)])
        literal(ws.cell(ws.max_row,1),k)
    detail=wb.create_sheet("Transactions")
    detail.append(["Category","Amount"])
    for k,v in records:
        detail.append([None,float(v)])
        literal(detail.cell(detail.max_row,1),k)
    for sheet in (ws,detail):
        for c in sheet[1]:
            c.font=Font(bold=True,color="FFFFFF")
            c.fill=PatternFill("solid",fgColor="183B56")
        for c in sheet["B"][1:]:
            c.number_format="#,##0.00"
        sheet.column_dimensions["A"].width=30
        sheet.column_dimensions["B"].width=18
        sheet.freeze_panes="A2"
        sheet.auto_filter.ref=sheet.dimensions
    if totals:
        chart=BarChart()
        chart.title="Sales by category"
        chart.add_data(Reference(ws,min_col=2,min_row=1,max_row=ws.max_row),titles_from_data=True)
        chart.set_categories(Reference(ws,min_col=1,min_row=2,max_row=ws.max_row))
        ws.add_chart(chart,"D2")
    wb.save(output)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("output")
    a=p.parse_args()
    report(a.source,a.output)
