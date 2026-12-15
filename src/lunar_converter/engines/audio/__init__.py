from pathlib import Path
import json
import os
import subprocess
import tempfile

PRESETS = {
    ".mp3": ("libmp3lame", "-b:a", "320k"),
    ".flac": ("flac",),
    ".wav": ("pcm_s16le",),
    ".ogg": ("libvorbis", "-q:a", "6"),
    ".opus": ("libopus", "-b:a", "128k"),
    ".m4a": ("aac", "-b:a", "256k"),
}
INPUTS = frozenset(PRESETS) | {".aac", ".aiff", ".ape", ".wma", ".alac", ".ac3"}

def executable_path(path):
    path = Path(path)
    if not path.is_absolute() or not path.is_file() or path.suffix.lower() in {".bat", ".cmd", ".ps1"}:
        raise ValueError("Expected trusted absolute executable path")
    return str(path)

def probe_audio(source, ffprobe):
    result = subprocess.run(
        [executable_path(ffprobe), "-v", "error", "-protocol_whitelist", "file",
         "-show_format", "-show_streams", "-of", "json", str(Path(source).resolve())],
        shell=False, capture_output=True, timeout=30)
    if result.returncode:
        raise ValueError("FFprobe could not read audio")
    data = json.loads(result.stdout)
    if not any(s.get("codec_type") == "audio" for s in data.get("streams", [])):
        raise ValueError("No audio stream found")
    return data

def convert_audio(source, destination, ffmpeg, ffprobe, timeout=3600):
    source, destination = Path(source), Path(destination)
    if source.suffix.lower() not in INPUTS or destination.suffix.lower() not in PRESETS:
        raise ValueError("Unsupported audio route")
    if not source.is_file():
        raise ValueError("Source must be a regular file")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    before = probe_audio(source, ffprobe)
    codec, *options = PRESETS[destination.suffix.lower()]
    with tempfile.TemporaryDirectory(prefix=".lunar-audio-", dir=destination.parent) as work:
        staged = Path(work) / ("output" + destination.suffix.lower())
        result = subprocess.run(
            [executable_path(ffmpeg), "-nostdin", "-v", "error", "-n",
             "-protocol_whitelist", "file", "-i", str(source.resolve()),
             "-map", "0:a:0", "-map_metadata", "0", "-c:a", codec, *options,
             str(staged.resolve())], shell=False, capture_output=True, timeout=timeout)
        if result.returncode or not staged.is_file() or staged.stat().st_size == 0:
            raise ValueError("FFmpeg conversion failed")
        after = probe_audio(staged, ffprobe)
        a = before.get("format", {}).get("duration")
        b = after.get("format", {}).get("duration")
        if a is not None and b is not None:
            if abs(float(a) - float(b)) > max(0.5, float(a) * 0.01):
                raise ValueError("Output duration mismatch")
        os.link(staged, destination)
    return destination
