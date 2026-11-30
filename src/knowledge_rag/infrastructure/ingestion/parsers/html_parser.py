from uuid import uuid4

from bs4 import BeautifulSoup

from knowledge_rag.domain.documents.structured_document import (
    DocumentElement,
    ElementType,
    StructuredDocument,
)
from knowledge_rag.infrastructure.ingestion.parsers._table_utils import (
    rows_to_markdown,
)

_UNWANTED_TAGS = ("script", "style", "noscript", "nav", "footer", "aside", "form")
_CONTAINER_TAGS = {"table", "ul", "ol"}
_CONTENT_TAGS = [
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "p",
    "table",
    "ul",
    "ol",
    "pre",
]


class HTMLParser:
    def parse(self, content: bytes) -> StructuredDocument:
        soup = BeautifulSoup(content, "html.parser")

        for unwanted in soup(list(_UNWANTED_TAGS)):
            unwanted.decompose()

        elements = []

        for node in soup.find_all(_CONTENT_TAGS):
            if self._has_ancestor(node, _CONTAINER_TAGS):
                continue

            if node.name == "table":
                text = self._table_to_text(node)
                element_type = ElementType.TABLE
                level = None
            elif node.name in ("ul", "ol"):
                text = "\n".join(
                    item.get_text(" ", strip=True) for item in node.find_all("li")
                )
                element_type = ElementType.LIST
                level = None
            elif node.name == "pre":
                text = node.get_text("\n").strip()
                element_type = ElementType.CODE
                level = None
            elif node.name.startswith("h"):
                text = node.get_text(" ", strip=True)
                element_type = ElementType.HEADING
                level = int(node.name[1])
            else:
                text = node.get_text(" ", strip=True)
                element_type = ElementType.PARAGRAPH
                level = None

            if not text:
                continue

            elements.append(
                DocumentElement(
                    id=uuid4(),
                    element_type=element_type,
                    text=text,
                    level=level,
                    metadata={"source_format": "html"},
                )
            )

        title = soup.title.get_text(strip=True) if soup.title else ""

        return StructuredDocument(
            title=title,
            elements=tuple(elements),
            page_count=None,
            metadata={"source_format": "html"},
        )

    @staticmethod
    def _has_ancestor(node, names: set[str]) -> bool:
        return any(parent.name in names for parent in node.parents)

    @staticmethod
    def _table_to_text(node) -> str:
        rows = [
            [cell.get_text(" ", strip=True) for cell in row.find_all(["th", "td"])]
            for row in node.find_all("tr")
        ]

        return rows_to_markdown(rows)
