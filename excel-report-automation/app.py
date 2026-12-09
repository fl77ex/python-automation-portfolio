import csv, argparse
from collections import defaultdict
from decimal import Decimal
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

def report(source, output):
    totals=defaultdict(Decimal)
    with open(source,newline='',encoding='utf-8') as f:
        for row in csv.DictReader(f): totals[row['category']]+=Decimal(row['amount'])
    wb=Workbook(); ws=wb.active; ws.title='Summary'; ws.append(['Category','Total'])
    for k,v in sorted(totals.items()): ws.append([k,float(v)])
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='183B56')
    for c in ws['B'][1:]: c.number_format='#,##0.00'
    ws.column_dimensions['A'].width=25; ws.column_dimensions['B'].width=18; ws.freeze_panes='A2'; wb.save(output)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('source'); p.add_argument('output'); a=p.parse_args(); report(a.source,a.output)
