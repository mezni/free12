from collections.abc import Iterator
from io import BytesIO
from uuid import uuid4

from docx import Document as WordDocument
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph

from knowledge_rag.domain.documents.structured_document import (
    DocumentElement,
    ElementType,
    StructuredDocument,
)
from knowledge_rag.infrastructure.ingestion.parsers._table_utils import (
    rows_to_markdown,
)


class DOCXParser:
    def parse(self, content: bytes) -> StructuredDocument:
        document = WordDocument(BytesIO(content))
        elements = []

        for block in self._iter_blocks(document):
            if isinstance(block, Paragraph):
                element = self._paragraph_to_element(block)

                if element is not None:
                    elements.append(element)
                continue

            table_text = rows_to_markdown(
                [[cell.text for cell in row.cells] for row in block.rows]
            )

            if table_text:
                elements.append(
                    DocumentElement(
                        id=uuid4(),
                        element_type=ElementType.TABLE,
                        text=table_text,
                        metadata={"source_format": "docx"},
                    )
                )

        title = (document.core_properties.title or "").strip()

        return StructuredDocument(
            title=title,
            elements=tuple(elements),
            page_count=None,
            metadata={"source_format": "docx"},
        )

    @staticmethod
    def _iter_blocks(document) -> Iterator[Paragraph | Table]:
        for child in document.element.body.iterchildren():
            if isinstance(child, CT_P):
                yield Paragraph(child, document)
            elif isinstance(child, CT_Tbl):
                yield Table(child, document)

    @staticmethod
    def _paragraph_to_element(
        paragraph: Paragraph,
    ) -> DocumentElement | None:
        text = paragraph.text.strip()

        if not text:
            return None

        style_name = paragraph.style.name if paragraph.style else ""
        normalized_style = style_name.lower()

        element_type = ElementType.PARAGRAPH
        level = None

        if normalized_style.startswith("heading"):
            element_type = ElementType.HEADING
            level = DOCXParser._heading_level(style_name)
        elif normalized_style.startswith("title"):
            element_type = ElementType.HEADING
            level = 1
        elif normalized_style.startswith("list"):
            element_type = ElementType.LIST
        elif normalized_style.startswith("caption"):
            element_type = ElementType.CAPTION

        return DocumentElement(
            id=uuid4(),
            element_type=element_type,
            text=text,
            level=level,
            metadata={
                "source_format": "docx",
                "style": style_name,
            },
        )

    @staticmethod
    def _heading_level(style_name: str) -> int | None:
        try:
            return int(style_name.split()[-1])
        except (IndexError, ValueError):
            return None
