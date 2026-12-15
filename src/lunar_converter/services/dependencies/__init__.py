from dataclasses import dataclass
from shutil import which
from pathlib import Path
import subprocess

TOOLS = {
    "ffmpeg": ("ffmpeg", "-version"),
    "ffprobe": ("ffprobe", "-version"),
    "pandoc": ("pandoc", "--version"),
    "libreoffice": ("soffice", "--version"),
    "blender": ("blender", "--version"),
    "tesseract": ("tesseract", "--version"),
}

@dataclass(frozen=True)
class ToolStatus:
    name: str
    path: str | None
    status: str
    version: str | None = None

def discover():
    """Discover PATH executables without executing them."""
    return [ToolStatus(name, path, "found" if path else "missing")
            for name, args in TOOLS.items() for path in [which(args[0])]]

def probe(name: str, path: str) -> ToolStatus:
    """Explicitly probe a trusted executable selected by the caller."""
    executable = Path(path)
    if not executable.is_absolute() or not executable.is_file():
        raise ValueError("Expected an absolute executable path")
    if executable.suffix.lower() in (".bat", ".cmd", ".ps1"):
        raise ValueError("Script launchers are not supported")
    args = TOOLS[name]
    try:
        result = subprocess.run([str(executable), *args[1:]], shell=False,
                                capture_output=True, timeout=10,
                                text=True, errors="replace")
        lines = (result.stdout or result.stderr).splitlines()
        return ToolStatus(name, path, "ready" if result.returncode == 0 else "failed",
                          lines[0][:300] if lines else None)
    except (OSError, subprocess.TimeoutExpired):
        return ToolStatus(name, path, "failed")
