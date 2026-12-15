import json
import tomllib
import datetime

def structured_export(text, source, target):
    if target not in {".md", ".txt"}:
        raise ValueError("Unsupported output")
    if source == ".toml":
        value = tomllib.loads(text)
        def encode(value):
            if isinstance(value, (datetime.date, datetime.time, datetime.datetime)):
                return value.isoformat()
            raise TypeError("Unsupported TOML value")
        output = json.dumps(value, ensure_ascii=False, indent=2, default=encode, allow_nan=False)
    elif source == ".yaml" or source == ".yml":
        try:
            import yaml
        except ImportError as exc:
            raise ValueError("Install optional YAML dependencies") from exc
        # Preserve source spelling and comments; validate syntax without constructing objects.
        for _ in yaml.parse(text, Loader=yaml.SafeLoader):
            pass
        output = text
    elif source in {".xml", ".fb2"}:
        try:
            from defusedxml.ElementTree import fromstring
        except ImportError as exc:
            raise ValueError("Install optional XML dependencies") from exc
        root = fromstring(text, forbid_dtd=True, forbid_entities=True, forbid_external=True)
        if source == ".fb2":
            bodies = [node for node in root if node.tag.rsplit("}", 1)[-1] == "body"]
            if not bodies:
                raise ValueError("FB2 body missing")
            output = "\n\n".join("".join(node.itertext()).strip() for body in bodies for node in body.iter() if node.tag.rsplit("}", 1)[-1] in {"p", "subtitle", "v"} and "".join(node.itertext()).strip())
        else:
            output = text
    else:
        raise ValueError("Unsupported structured format")
    if target == ".md" and source != ".fb2":
        import re
        fence = "`" * max(3, 1 + max((len(x) for x in re.findall(r"`+", output)), default=0))
        language = {".toml": "json", ".yaml": "yaml", ".yml": "yaml", ".xml": "xml"}[source]
        return fence + language + "\n" + output.rstrip("\n") + "\n" + fence + "\n"
    return output.rstrip("\n") + "\n"
