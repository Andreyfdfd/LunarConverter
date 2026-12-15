from types import SimpleNamespace
import pytest
from lunar_converter.engines import audio

def test_conversion(tmp_path, monkeypatch):
    source = tmp_path / "source.wav"
    source.write_bytes(b"source")
    destination = tmp_path / "out.flac"
    exe = tmp_path / "ffmpeg.exe"
    exe.touch()
    monkeypatch.setattr(audio, "probe_audio", lambda *args: {"format": {"duration": "2"}})
    def fake(args, **kwargs):
        from pathlib import Path
        assert kwargs["shell"] is False
        assert "-map_metadata" in args
        Path(args[-1]).write_bytes(b"converted")
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(audio.subprocess, "run", fake)
    audio.convert_audio(source, destination, exe, exe)
    assert destination.read_bytes() == b"converted"
    assert source.read_bytes() == b"source"

def test_no_overwrite(tmp_path):
    source = tmp_path / "source.wav"
    source.touch()
    destination = tmp_path / "out.mp3"
    destination.write_bytes(b"old")
    with pytest.raises(FileExistsError):
        audio.convert_audio(source, destination, None, None)
    assert destination.read_bytes() == b"old"

def test_duration_mismatch(tmp_path, monkeypatch):
    from pathlib import Path
    source = tmp_path / "source.wav"
    source.touch()
    destination = tmp_path / "out.flac"
    exe = tmp_path / "ffmpeg.exe"
    exe.touch()
    values = iter([{"format": {"duration": "10"}}, {"format": {"duration": "2"}}])
    monkeypatch.setattr(audio, "probe_audio", lambda *args: next(values))
    def fake(args, **kwargs):
        Path(args[-1]).write_bytes(b"converted")
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(audio.subprocess, "run", fake)
    with pytest.raises(ValueError, match="duration"):
        audio.convert_audio(source, destination, exe, exe)
    assert not destination.exists()
