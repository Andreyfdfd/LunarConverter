from lunar_converter.services import dependencies as d

def test_discovery(monkeypatch):
    monkeypatch.setattr(d, "which", lambda name: "/tools/ffmpeg" if name == "ffmpeg" else None)
    results = {item.name: item for item in d.discover()}
    assert results["ffmpeg"].status == "found"
    assert results["pandoc"].status == "missing"
