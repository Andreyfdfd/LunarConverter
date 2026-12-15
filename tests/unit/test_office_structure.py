import json
from openpyxl import Workbook
from pptx import Presentation
from pptx.util import Inches
from lunar_converter.core.routing import convert

def test_workbook(tmp_path):
    source = tmp_path / "test.xlsx"
    book = Workbook()
    sheet = book.active
    sheet["A1"] = "Луна"
    sheet["B2"] = "=1+2"
    sheet.merge_cells("C3:D3")
    sheet.column_dimensions["A"].width = 22
    book.save(source)
    before = source.read_bytes()
    output = convert(source, tmp_path / "test.txt")
    data = json.loads(output.read_text(encoding="utf-8"))["sheets"][0]
    assert data["cells"][1]["value"] == "=1+2"
    assert data["merged_ranges"] == ["C3:D3"]
    assert data["column_widths"]["A"] == 22
    assert source.read_bytes() == before

def test_slides(tmp_path):
    source = tmp_path / "test.pptx"
    deck = Presentation()
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    shape = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(3), Inches(1))
    shape.text = "Луна"
    deck.save(source)
    output = convert(source, tmp_path / "test.txt")
    data = json.loads(output.read_text(encoding="utf-8"))
    item = data["slides"][0]["shapes"][0]
    assert item["left_emu"] == 914400
    assert item["paragraphs"] == ["Луна"]
