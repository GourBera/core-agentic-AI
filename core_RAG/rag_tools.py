import pymupdf
import pdfplumber
from pathlib import Path


pdf_path = Path(__file__).resolve().parents[1] / "azure_ai" / "wordpress-pdf-invoice-plugin-sample.pdf"
doc = pymupdf.open(pdf_path)
page = doc[0]
text = page.get_text("text")
with pdfplumber.open(pdf_path) as pdf:
    page_pdfplumber = pdf.pages[0]
    invoice_table = page_pdfplumber.crop((340, 114, 552, 194)).extract_table({
        "vertical_strategy": "lines",
        "horizontal_strategy": "lines",
    })
    line_items_raw = page_pdfplumber.crop((42, 240, 552, 390)).extract_table({
        "vertical_strategy": "lines",
        "horizontal_strategy": "lines",
    })
    totals_table = page_pdfplumber.crop((340, 389, 552, 437)).extract_table({
        "vertical_strategy": "lines",
        "horizontal_strategy": "lines",
    })

line_items_table = []
for row in line_items_raw:
    if not row:
        continue
    c0 = (row[0] or "").strip()
    if c0.startswith("Hrs/Qty") or c0[:1].isdigit():
        line_items_table.append(row)

tables = [invoice_table, line_items_table, totals_table]
# page.get_pixmap(dpi=150).save("page_0.png")
for i, table in enumerate(tables[:3], start=1):
    print(f"Table {i}:")
    for row in table:
        print(row)
    print()


# Extract and find line by line text from a PDF
with pdfplumber.open(pdf_path) as pdf:
    page = pdf.pages[0]
    tables = page.extract_tables({
        "vertical_strategy": "text",
        "horizontal_strategy": "text",
        "intersection_tolerance": 5,
    })
print(tables)
