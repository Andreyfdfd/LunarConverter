import pytest
from lunar_converter.engines.documents.data_formats import structured_export

def test_toml():
    assert '"name": "Луна"' in structured_export('name = "Луна"', ".toml", ".md")

def test_yaml():
    assert "name: Луна" in structured_export("name: Луна", ".yaml", ".txt")

def test_xml():
    assert "<a>Луна</a>" in structured_export("<a>Луна</a>", ".xml", ".md")

def test_xml_dtd():
    from defusedxml.common import DTDForbidden
    with pytest.raises(DTDForbidden):
        structured_export("<!DOCTYPE a><a/>", ".xml", ".txt")

def test_fb2():
    assert structured_export("<FictionBook><body><section><p>Луна</p></section></body></FictionBook>", ".fb2", ".txt") == "Луна\n"
