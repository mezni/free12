import re
from uuid import uuid4

from knowledge_rag.domain.documents.structured_document import (
    DocumentElement,
    ElementType,
    StructuredDocument,
)

_HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")
_LIST_PATTERN = re.compile(r"^(?:[-*+]|\d+\.)\s+")


class MarkdownParser:
    def parse(self, content: bytes) -> StructuredDocument:
        text = content.decode("utf-8-sig")
        elements = []

        paragraph: list[str] = []
        list_items: list[str] = []
        table_lines: list[str] = []

        def add_element(
            element_type: ElementType,
            value: str,
            level: int | None = None,
        ) -> None:
            value = value.strip()

            if not value:
                return

            elements.append(
                DocumentElement(
                    id=uuid4(),
                    element_type=element_type,
                    text=value,
                    level=level,
                    metadata={"source_format": "md"},
                )
            )

        def flush() -> None:
            if paragraph:
                add_element(ElementType.PARAGRAPH, "\n".join(paragraph))
                paragraph.clear()

            if list_items:
                add_element(ElementType.LIST, "\n".join(list_items))
                list_items.clear()

            if table_lines:
                add_element(ElementType.TABLE, "\n".join(table_lines))
                table_lines.clear()

        lines = text.splitlines()
        index = 0

        while index < len(lines):
            stripped = lines[index].strip()

            if stripped.startswith("```"):
                flush()

                code_lines = []
                index += 1

                while index < len(lines) and not lines[index].strip().startswith("```"):
                    code_lines.append(lines[index])
                    index += 1

                add_element(ElementType.CODE, "\n".join(code_lines))
                index += 1
                continue

            heading = _HEADING_PATTERN.match(stripped)

            if heading:
                flush()
                add_element(
                    ElementType.HEADING,
                    heading.group(2),
                    level=len(heading.group(1)),
                )
                index += 1
                continue

            if not stripped:
                flush()
                index += 1
                continue

            if stripped.startswith("|") and stripped.endswith("|"):
                if paragraph or list_items:
                    flush()

                table_lines.append(stripped)
                index += 1
                continue

            if _LIST_PATTERN.match(stripped):
                if paragraph or table_lines:
                    flush()

                list_items.append(_LIST_PATTERN.sub("", stripped))
                index += 1
                continue

            if list_items or table_lines:
                flush()

            paragraph.append(stripped)
            index += 1

        flush()

        return StructuredDocument(
            title="",
            elements=tuple(elements),
            page_count=None,
            metadata={"source_format": "md"},
        )
