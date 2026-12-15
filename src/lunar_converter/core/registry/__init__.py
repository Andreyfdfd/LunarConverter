ROUTES = {".txt": (".md",), ".md": (".txt",)}

def supports(source: str, target: str) -> bool:
    return target.lower() in ROUTES.get(source.lower(), ())
