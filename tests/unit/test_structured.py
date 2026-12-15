import pytest
from lunar_converter.engines.documents.structured import table_to_markdown, json_to_text

def test_csv():
    assert table_to_markdown('Имя,Значение\n"а,б",2\n') == "| Имя | Значение |\n| --- | --- |\n| а,б | 2 |\n"

def test_tsv():
    assert "&#124;" in table_to_markdown("a\tb\nx|y\tz", "\t")

def test_ragged():
    with pytest.raises(ValueError):
        table_to_markdown("a,b\nx")

def test_json():
    assert '"имя": "Луна"' in json_to_text('{"имя":"Луна"}')

def test_duplicate():
    with pytest.raises(ValueError):
        json_to_text('{"a":1,"a":2}')
