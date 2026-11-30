from uuid import uuid4

from knowledge_rag.domain.documents.structured_document import (
    DocumentElement,
    ElementType,
    StructuredDocument,
)


class TextParser:
    def parse(self, content: bytes) -> StructuredDocument:
        text = content.decode("utf-8-sig")

        elements = []

        for paragraph in text.split("\n\n"):
            paragraph = paragraph.strip()

            if not paragraph:
                continue

            elements.append(
                DocumentElement(
                    id=uuid4(),
                    element_type=ElementType.PARAGRAPH,
                    text=paragraph,
                    metadata={"source_format": "txt"},
                )
            )

        return StructuredDocument(
            title="",
            elements=tuple(elements),
            page_count=None,
            metadata={"source_format": "txt"},
        )
