from knowledge_rag.domain.documents.extraction_quality import (
    ExtractionQuality,
)
from knowledge_rag.domain.documents.structured_document import (
    ElementType,
    StructuredDocument,
)


class AssessExtractionQuality:
    def execute(
        self,
        document: StructuredDocument,
    ) -> ExtractionQuality:
        elements = document.elements

        character_count = sum(len(element.text) for element in elements)

        empty_count = sum(not element.text.strip() for element in elements)

        table_count = sum(
            element.element_type == ElementType.TABLE for element in elements
        )

        warnings = []

        if character_count == 0:
            warnings.append("No extractable text")

        if document.page_count and not elements:
            warnings.append("Pages contain no extracted elements")

        if document.page_count is None:
            warnings.append("Page count unavailable")

        return ExtractionQuality(
            character_count=character_count,
            element_count=len(elements),
            empty_element_count=empty_count,
            table_count=table_count,
            page_count=document.page_count,
            warnings=tuple(warnings),
        )
