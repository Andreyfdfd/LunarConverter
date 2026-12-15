import json
from pathlib import Path
import zipfile

def check_package(source):
    if Path(source).stat().st_size > 64 * 1024 * 1024:
        raise ValueError("Office package exceeds input limit")
    with zipfile.ZipFile(source) as archive:
        entries = archive.infolist()
        if len(entries) > 10000 or sum(e.file_size for e in entries) > 256 * 1024 * 1024:
            raise ValueError("Office package exceeds expansion limits")

def extract_workbook(source, target):
    from openpyxl import load_workbook
    check_package(source)
    book = load_workbook(source, data_only=False, keep_links=False)
    sheets = []
    count = 0
    try:
        for sheet in book.worksheets:
            count += sheet.max_row * sheet.max_column
            if count > 200000:
                raise ValueError("Workbook exceeds cell limit")
            cells = []
            for row in sheet.iter_rows():
                for cell in row:
                    if cell.value is not None:
                        cells.append({"address": cell.coordinate, "value": str(cell.value),
                            "type": cell.data_type, "number_format": cell.number_format,
                            "style_id": cell.style_id})
            sheets.append({"name": sheet.title, "state": sheet.sheet_state,
                "merged_ranges": sorted(str(r) for r in sheet.merged_cells.ranges),
                "column_widths": {k: v.width for k,v in sheet.column_dimensions.items()},
                "row_heights": {str(k): v.height for k,v in sheet.row_dimensions.items()},
                "cells": cells})
    finally:
        book.close()
    return export_structure({"kind": "workbook", "schema_version": 1, "sheets": sheets}, target)

def export_structure(data, target):
    import re
    content = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
    if target == ".txt":
        return content + "\n"
    if target != ".md":
        raise ValueError("Unsupported output")
    fence = "`" * max(3, 1 + max((len(x) for x in re.findall(r"`+", content)), default=0))
    return fence + "json\n" + content + "\n" + fence + "\n"
