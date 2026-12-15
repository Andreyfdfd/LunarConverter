from types import SimpleNamespace
import pytest
from lunar_converter.core import routing
from lunar_converter.engines.documents import office

def test_html_route(tmp_path, monkeypatch):
    source = tmp_path / "source.html"
    source.write_text("<h1>Hello</h1>", encoding="utf-8")
    target = tmp_path / "out.md"
    exe = tmp_path / "pandoc.exe"
    exe.touch()
    def fake(args, **kwargs):
        assert "--sandbox" in args
        assert "--from=html" in args
        assert kwargs["input"] == b"<h1>Hello</h1>"
        return SimpleNamespace(returncode=0, stdout=b"# Hello\n", stderr=b"")
    monkeypatch.setattr(office.subprocess, "run", fake)
    routing.convert(source, target, pandoc=exe)
    assert target.read_text() == "# Hello\n"

def test_missing_engine(tmp_path):
    source = tmp_path / "a.docx"
    source.touch()
    with pytest.raises(ValueError, match="Pandoc"):
        routing.convert(source, tmp_path / "out.md")

def test_archive_limit(tmp_path, monkeypatch):
    import zipfile
    source = tmp_path / "a.docx"
    with zipfile.ZipFile(source, "w") as archive:
        archive.writestr("document.xml", "hello")
    exe = tmp_path / "pandoc.exe"
    exe.touch()
    monkeypatch.setattr(office, "MAX_EXPANDED", 1)
    with pytest.raises(ValueError, match="archive"):
        office.extract_document(source, ".md", exe)
