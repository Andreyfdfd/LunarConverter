from pathlib import Path

def extract_pdf(source: Path, target: str) -> str:
    if target not in {".md", ".txt"}:
        raise ValueError("Unsupported PDF output")
    if source.stat().st_size > 64 * 1024 * 1024:
        raise ValueError("PDF exceeds input limit")
    try:
        import pdfplumber
    except ImportError as exc:
        raise ValueError("Install the optional PDF dependencies") from exc
    parts = []
    total = 0
    with pdfplumber.open(source) as document:
        if len(document.pages) > 2000:
            raise ValueError("PDF exceeds page limit")
        for number, page in enumerate(document.pages, 1):
            text = page.extract_text() or ""
            if not text.strip():
                raise ValueError(f"Page {number} has no extractable text; OCR required")
            total += len(text)
            if total > 32 * 1024 * 1024:
                raise ValueError("PDF text exceeds output limit")
            if target == ".md":
                parts.append(f"## Page {number}\n\n{text}")
            else:
                parts.append(text)
            page.close()
    if not parts:
        raise ValueError("Empty PDF")
    return "\n\n".join(parts) + "\n"
