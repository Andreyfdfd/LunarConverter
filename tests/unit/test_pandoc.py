from types import SimpleNamespace
from lunar_converter.engines.documents import pandoc

def test_render(tmp_path, monkeypatch):
    executable = tmp_path / "pandoc.exe"
    executable.touch()
    def fake(args, **kwargs):
        assert "--sandbox" in args
        assert kwargs["shell"] is False
        assert kwargs["input"] == b"# Hello"
        return SimpleNamespace(returncode=0, stdout=b"Hello\n", stderr=b"")
    monkeypatch.setattr(pandoc.subprocess, "run", fake)
    assert pandoc.render_markdown("# Hello", executable) == "Hello\n"
