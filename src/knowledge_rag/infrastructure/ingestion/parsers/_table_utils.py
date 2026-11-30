def rows_to_markdown(rows: list[list[object]]) -> str:
    normalized_rows = [
        [str(cell or "").replace("\n", " ").strip() for cell in row] for row in rows
    ]

    normalized_rows = [row for row in normalized_rows if any(cell for cell in row)]

    if not normalized_rows:
        return ""

    width = max(len(row) for row in normalized_rows)
    normalized_rows = [row + [""] * (width - len(row)) for row in normalized_rows]

    header = normalized_rows[0]
    separator = ["---"] * width

    markdown_rows = [
        "| " + " | ".join(header) + " |",
        "| " + " | ".join(separator) + " |",
    ]

    for row in normalized_rows[1:]:
        markdown_rows.append("| " + " | ".join(row) + " |")

    return "\n".join(markdown_rows)
