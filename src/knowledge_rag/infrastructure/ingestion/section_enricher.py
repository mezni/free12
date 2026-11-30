from dataclasses import replace

from knowledge_rag.domain.documents.structured_document import (
    ElementType,
    StructuredDocument,
)


class SectionEnricher:
    def enrich(
        self,
        document: StructuredDocument,
    ) -> StructuredDocument:
        current_section = None
        enriched_elements = []

        for element in document.elements:
            if element.element_type == ElementType.HEADING:
                current_section = element.text

            enriched_elements.append(
                replace(
                    element,
                    section_title=current_section,
                )
            )

        return replace(
            document,
            elements=tuple(enriched_elements),
        )
