import shutil
import wave
from pathlib import Path
import pytest
from lunar_converter.engines.audio import convert_audio, probe_audio

def test_real_ffmpeg(tmp_path):
    ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        pytest.skip("FFmpeg/FFprobe not installed")
    source = tmp_path / "source.wav"
    with wave.open(str(source), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(16000)
        w.writeframes(b"\x00\x00" * 16000)
    original = source.read_bytes()
    target = tmp_path / "out.flac"
    convert_audio(source, target, Path(ffmpeg).resolve(), Path(ffprobe).resolve())
    assert any(s.get("codec_name") == "flac" for s in probe_audio(target, Path(ffprobe).resolve())["streams"])
    assert source.read_bytes() == original
