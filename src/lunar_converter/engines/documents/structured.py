import csv
import io
import json

def table_to_markdown(text: str, delimiter: str = ",") -> str:
    rows = list(csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True))
    if not rows:
        return ""
    width = len(rows[0])
    if not width or any(len(row) != width for row in rows):
        raise ValueError("Inconsistent table width")
    def cell(value):
        return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\\", "&#92;").replace("|", "&#124;").replace("`", "&#96;").replace("*", "&#42;").replace("_", "&#95;").replace("[", "&#91;").replace("]", "&#93;").replace("\r\n", "<br>").replace("\n", "<br>").replace("\r", "<br>")
    def line(row):
        return "| " + " | ".join(map(cell, row)) + " |"
    return "\n".join([line(rows[0]), line(["---"] * width), *(line(row) for row in rows[1:])]) + "\n"

def json_to_text(text: str) -> str:
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("Duplicate JSON key")
            result[key] = value
        return result
    def invalid(value):
        raise ValueError("Invalid JSON constant: " + value)
    value = json.loads(text, object_pairs_hook=pairs, parse_constant=invalid)
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
