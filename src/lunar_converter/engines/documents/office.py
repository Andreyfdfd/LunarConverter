from pathlib import Path
import subprocess
import tempfile
import zipfile

READERS = {".docx": "docx", ".odt": "odt", ".html": "html", ".xhtml": "html", ".rtf": "rtf", ".rst": "rst", ".tex": "latex", ".epub": "epub"}
WRITERS = {".md": "gfm", ".txt": "plain"}
MAX_INPUT = 64 * 1024 * 1024
MAX_EXPANDED = 256 * 1024 * 1024

def extract_document(source, target_suffix, pandoc):
    source, pandoc = Path(source), Path(pandoc)
    reader = READERS[source.suffix.lower()]
    writer = WRITERS[target_suffix]
    if not pandoc.is_absolute() or not pandoc.is_file() or pandoc.suffix.lower() in {".bat", ".cmd", ".ps1"}:
        raise ValueError("Trusted absolute Pandoc executable required")
    with source.open("rb") as stream:
        raw = stream.read(MAX_INPUT + 1)
    if len(raw) > MAX_INPUT:
        raise ValueError("Document exceeds input limit")
    if reader in {"docx", "odt", "epub"}:
        import io
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            entries = archive.infolist()
            if len(entries) > 10000 or sum(x.file_size for x in entries) > MAX_EXPANDED:
                raise ValueError("Document archive exceeds limits")
    with tempfile.TemporaryDirectory(prefix="lunar-document-") as work:
        result = subprocess.run(
            [str(pandoc), "--sandbox", "--from=" + reader, "--to=" + writer, "--wrap=none"],
            input=raw, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            cwd=work, shell=False, timeout=120)
    if result.returncode:
        raise ValueError("Pandoc extraction failed: " + result.stderr[:2048].decode("utf-8", errors="replace"))
    if len(result.stdout) > MAX_EXPANDED:
        raise ValueError("Document output exceeds limit")
    return result.stdout.decode("utf-8")
