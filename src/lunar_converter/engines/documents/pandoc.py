from pathlib import Path
import subprocess
import tempfile

FORMATS = {".md": "gfm", ".txt": "plain", ".docx": "docx",
           ".odt": "odt", ".html": "html", ".epub": "epub",
           ".rst": "rst", ".tex": "latex"}

def render_markdown(text: str, executable: Path, timeout: int = 60) -> str:
    """Render Markdown as plain text with a caller-approved Pandoc executable."""
    executable = Path(executable)
    if not executable.is_absolute() or not executable.is_file():
        raise ValueError("Expected absolute Pandoc executable path")
    if executable.suffix.lower() in {".bat", ".cmd", ".ps1"}:
        raise ValueError("Script launchers are not supported")
    with tempfile.TemporaryDirectory(prefix="lunar-pandoc-") as work:
        result = subprocess.run(
            [str(executable), "--sandbox", "--from=gfm", "--to=plain", "--wrap=none"],
            input=text.encode("utf-8"), stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, cwd=work, shell=False, timeout=timeout)
    if result.returncode:
        raise ValueError("Pandoc failed: " + result.stderr[:2048].decode("utf-8", errors="replace"))
    return result.stdout.decode("utf-8")
