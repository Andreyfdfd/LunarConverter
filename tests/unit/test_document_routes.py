from lunar_converter.core import routing

def test_cp1251_route(tmp_path):
    source = tmp_path / "a.txt"
    source.write_bytes("Привет".encode("cp1251"))
    target = tmp_path / "a.md"
    routing.convert(source, target, encoding="cp1251")
    assert "Привет" in target.read_text(encoding="utf-8")

def test_rendered_route(tmp_path, monkeypatch):
    source = tmp_path / "a.md"
    source.write_text("# Hello", encoding="utf-8")
    target = tmp_path / "a.txt"
    monkeypatch.setattr(routing, "render_markdown", lambda text, executable: "Hello\n")
    routing.convert(source, target, pandoc=tmp_path / "pandoc")
    assert target.read_text(encoding="utf-8") == "Hello\n"
