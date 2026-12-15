def convert_text(data: str, source: str, target: str) -> str:
    if (source, target) == (".txt", ".md"):
        # Preserve literal text in a fenced block, including embedded backticks.
        import re
        fence = "`" * max(3, 1 + max((len(x) for x in re.findall(r"`+", data)), default=0))
        return fence + "\n" + data + ("" if data.endswith("\n") else "\n") + fence + "\n"
    if (source, target) == (".md", ".txt"):
        # Raw Markdown source export; semantic rendering is a later adapter.
        return data
    from lunar_converter.engines.documents.structured import table_to_markdown, json_to_text
    if source in (".csv", ".tsv") and target == ".md":
        return table_to_markdown(data, "," if source == ".csv" else "\t")
    if (source, target) == (".json", ".txt"):
        return json_to_text(data)
    if source in {".toml", ".yaml", ".yml", ".xml", ".fb2"}:
        from lunar_converter.engines.documents.data_formats import structured_export
        return structured_export(data, source, target)
    raise ValueError("Unsupported route")
