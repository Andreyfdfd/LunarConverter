from pathlib import Path
import os
import tempfile
from lunar_converter.core.registry import supports
from lunar_converter.engines.documents import convert_text

from lunar_converter.engines.documents.encoding import decode_text
from lunar_converter.engines.documents.pandoc import render_markdown

from lunar_converter.engines.documents.office import READERS, WRITERS, extract_document

from lunar_converter.engines.documents.pdf import extract_pdf
from lunar_converter.engines.documents.legacy import extract_doc

from lunar_converter.engines.documents.spreadsheets import extract_workbook
from lunar_converter.engines.documents.slides import extract_slides

MAX_BYTES = 32 * 1024 * 1024

def convert(source: Path, destination: Path, *, encoding: str = "auto", pandoc: Path | None = None, soffice: Path | None = None) -> Path:
    source, destination = Path(source), Path(destination)
    a, b = source.suffix.lower(), destination.suffix.lower()
    office_route = a in READERS and b in WRITERS
    special_route = a in {'.pdf', '.doc', '.xlsx', '.pptx', '.xls', '.ods', '.ppt', '.odp'} and b in WRITERS
    if not supports(a, b) and not office_route and not special_route:
        raise ValueError("Unsupported route")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    if not source.is_file():
        raise ValueError("Source must be a regular file")
    if special_route:
        if a == '.xlsx':
            output = extract_workbook(source, b)
        elif a == '.pptx':
            output = extract_slides(source, b)
        elif a == '.pdf':
            output = extract_pdf(source, b)
        else:
            if soffice is None:
                raise ValueError('LibreOffice required for legacy office formats')
            if a == '.doc' and pandoc is None:
                raise ValueError('Pandoc required for DOC')
            output = extract_doc(source, b, soffice, pandoc)
    elif office_route:
        if pandoc is None:
            raise ValueError("Pandoc is required for this document route")
        output = extract_document(source, b, pandoc)
    else:
        with source.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("Text file exceeds 32 MiB limit")
        data = decode_text(raw, encoding)
        if pandoc is not None and (a, b) == (".md", ".txt"):
            output = render_markdown(data, pandoc)
        else:
            output = convert_text(data, a, b)
    result = output.encode("utf-8")
    fd, name = tempfile.mkstemp(dir=destination.parent, prefix=".lunar-")
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(result)
            stream.flush()
            os.fsync(stream.fileno())
        if Path(name).read_bytes() != result:
            raise OSError("Output verification failed")
        # Atomic publication without replacing an existing destination.
        os.link(name, destination)
    finally:
        Path(name).unlink(missing_ok=True)
    return destination
