import pytest
from lunar_converter.engines.documents.encoding import decode_text

@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig", "utf-16"])
def test_auto(encoding):
    assert decode_text("Привет".encode(encoding)) == "Привет"

def test_cp1251_explicit():
    assert decode_text("Привет".encode("cp1251"), "cp1251") == "Привет"

def test_invalid_auto():
    with pytest.raises(UnicodeError):
        decode_text(b"\xff")
