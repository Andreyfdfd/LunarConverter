# Document-first development
Owner priority: complete document conversion before expanding audio.
First: TXT, Markdown, CSV, TSV, JSON, HTML, DOCX, ODT, RTF, PDF text extraction; then legacy DOC, OCR, spreadsheets, presentations, ebooks and other formats.
Markdown and TXT are primary outputs. Preserve structure and original files; report extraction losses. Use explicit encoding selection when ambiguous. Never advertise untested routes as verified.
Current increment: structured CSV/TSV tables and JSON text export. CSV/TSV first row is treated as header; ragged rows rejected. JSON formatting is semantic, not byte-preserving; duplicate keys rejected. PDF and office routes remain pending.
