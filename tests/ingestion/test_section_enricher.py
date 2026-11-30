from uuid import uuid4

from knowledge_rag.domain.documents.structured_document import (
    DocumentElement,
    ElementType,
    StructuredDocument,
)
from knowledge_rag.infrastructure.ingestion.section_enricher import (
    SectionEnricher,
)


def test_assigns_section_to_following_paragraphs():
    document = StructuredDocument(
        title="Contract",
        elements=(
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.HEADING,
                text="Termination",
            ),
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.PARAGRAPH,
                text="Notice must be provided.",
            ),
        ),
        page_count=1,
    )

    result = SectionEnricher().enrich(document)

    assert result.elements[0].section_title == "Termination"
    assert result.elements[1].section_title == "Termination"


def test_switches_section_when_new_heading_appears():
    document = StructuredDocument(
        title="Contract",
        elements=(
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.HEADING,
                text="Payment",
            ),
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.PARAGRAPH,
                text="Payment is due within 30 days.",
            ),
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.HEADING,
                text="Termination",
            ),
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.PARAGRAPH,
                text="Termination requires notice.",
            ),
        ),
        page_count=1,
    )

    result = SectionEnricher().enrich(document)

    assert result.elements[1].section_title == "Payment"
    assert result.elements[3].section_title == "Termination"
