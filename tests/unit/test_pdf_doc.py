from types import SimpleNamespace
import sys
import pytest
from lunar_converter.engines.documents.pdf import extract_pdf

def test_pdf_text(tmp_path, monkeypatch):
    source = tmp_path / "a.pdf"
    source.touch()
    class Document:
        pages = [SimpleNamespace(extract_text=lambda: "Привет", close=lambda: None)]
        def __enter__(self): return self
        def __exit__(self, *args): pass
    monkeypatch.setitem(sys.modules, "pdfplumber", SimpleNamespace(open=lambda path: Document()))
    assert extract_pdf(source, ".txt") == "Привет\n"
    assert "## Page 1" in extract_pdf(source, ".md")

def test_pdf_scan(tmp_path, monkeypatch):
    source = tmp_path / "a.pdf"
    source.touch()
    class Document:
        pages = [SimpleNamespace(extract_text=lambda: "")]
        def __enter__(self): return self
        def __exit__(self, *args): pass
    monkeypatch.setitem(sys.modules, "pdfplumber", SimpleNamespace(open=lambda path: Document()))
    with pytest.raises(ValueError, match="OCR"):
        extract_pdf(source, ".txt")

def test_doc_missing_engine(tmp_path):
    from lunar_converter.engines.documents.legacy import extract_doc
    with pytest.raises(ValueError, match="LibreOffice"):
        extract_doc(tmp_path / "a.doc", ".md", tmp_path / "missing.exe", None)
