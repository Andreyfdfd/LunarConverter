from types import SimpleNamespace
import pytest
from lunar_converter.engines.documents import ocr

def test_ocr(tmp_path, monkeypatch):
    image = tmp_path / "page.png"
    image.touch()
    exe = tmp_path / "tesseract.exe"
    exe.touch()
    def run(args, **kwargs):
        assert args[-2:] == ["-l", "rus+eng"]
        assert kwargs["shell"] is False
        return SimpleNamespace(returncode=0, stdout="Луна".encode())
    monkeypatch.setattr(ocr.subprocess, "run", run)
    assert ocr.recognize_image(image, exe) == "Луна"

def test_missing_executable(tmp_path):
    with pytest.raises(ValueError, match="Tesseract"):
        ocr.recognize_image(tmp_path / "page.png", tmp_path / "missing.exe")
