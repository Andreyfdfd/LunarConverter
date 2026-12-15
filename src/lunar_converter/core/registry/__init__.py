ROUTES = {".txt": (".md",), ".md": (".txt",), ".csv": (".md",), ".tsv": (".md",), ".json": (".txt",)}

def supports(source: str, target: str) -> bool:
    return target.lower() in ROUTES.get(source.lower(), ())
