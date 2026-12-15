from pathlib import Path
from types import SimpleNamespace
import pytest
from lunar_converter.core.routing import convert
from lunar_converter.engines.documents import legacy

@pytest.mark.parametrize("suffix,extension,adapter", [
    (".xls","xlsx","extract_workbook"), (".ods","xlsx","extract_workbook"),
    (".ppt","pptx","extract_slides"), (".odp","pptx","extract_slides")])
def test_legacy_route(tmp_path, monkeypatch, suffix, extension, adapter):
    source = tmp_path / ("source" + suffix)
    source.write_bytes(b"fixture")
    exe = tmp_path / "soffice.exe"
    exe.touch()
    def run(args, **kwargs):
        assert kwargs["shell"] is False
        assert "--headless" in args
        assert Path(args[-1]).suffix == suffix
        out = Path(args[args.index("--outdir")+1])
        (out / ("input." + extension)).write_bytes(b"converted")
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(legacy.subprocess, "run", run)
    monkeypatch.setattr(legacy, adapter, lambda path, target: "Луна")
    dest = convert(source, tmp_path / "result.md", soffice=exe)
    assert dest.read_text(encoding="utf-8") == "Луна"
    assert source.read_bytes() == b"fixture"

def test_missing_office(tmp_path):
    source = tmp_path / "a.xls"
    source.touch()
    with pytest.raises(ValueError, match="LibreOffice"):
        convert(source, tmp_path / "a.txt")
