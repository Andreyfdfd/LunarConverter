ROUTES = {".txt": (".md",), ".md": (".txt",), ".csv": (".md",), ".tsv": (".md",), ".json": (".txt",)}

ROUTES.update({suffix: (".md", ".txt") for suffix in (".toml", ".yaml", ".yml", ".xml", ".fb2")})

def supports(source: str, target: str) -> bool:
    return target.lower() in ROUTES.get(source.lower(), ())
