def convert_text(data: str, source: str, target: str) -> str:
    if (source, target) == (".txt", ".md"):
        # Preserve literal text in a fenced block, including embedded backticks.
        import re
        fence = "`" * max(3, 1 + max((len(x) for x in re.findall(r"`+", data)), default=0))
        return fence + "\n" + data + ("" if data.endswith("\n") else "\n") + fence + "\n"
    if (source, target) == (".md", ".txt"):
        # Raw Markdown source export; semantic rendering is a later adapter.
        return data
    raise ValueError("Unsupported route")
