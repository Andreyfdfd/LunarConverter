from pathlib import Path
import pytest
from lunar_converter.core.routing import convert

def test_utf8(tmp_path):
    source = tmp_path / "тест.txt"
    source.write_text("Привет", encoding="utf-8")
    target = tmp_path / "тест.md"
    convert(source, target)
    assert "Привет" in target.read_text(encoding="utf-8")
    assert source.read_text(encoding="utf-8") == "Привет"

def test_no_overwrite(tmp_path):
    source = tmp_path / "a.txt"
    target = tmp_path / "a.md"
    source.write_text("new")
    target.write_text("old")
    with pytest.raises(FileExistsError):
        convert(source, target)
    assert target.read_text() == "old"

def test_unsupported(tmp_path):
    with pytest.raises(ValueError):
        convert(tmp_path / "a.pdf", tmp_path / "a.md")

def test_invalid_encoding(tmp_path):
    source = tmp_path / "a.txt"
    source.write_bytes(b"\xff")
    target = tmp_path / "a.md"
    with pytest.raises(UnicodeError):
        convert(source, target)
    assert not target.exists()
