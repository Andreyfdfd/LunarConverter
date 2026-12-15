import codecs

def decode_text(raw: bytes, encoding: str = "auto") -> str:
    if encoding != "auto":
        if encoding not in {"utf-8", "utf-8-sig", "utf-16", "utf-16-le", "utf-16-be", "cp1251"}:
            raise ValueError("Unsupported text encoding")
        return raw.decode(encoding)
    if raw.startswith((codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)):
        raise ValueError("UTF-32 is not supported")
    if raw.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        return raw.decode("utf-16")
    return raw.decode("utf-8-sig")
