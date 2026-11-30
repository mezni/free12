from uuid import uuid4

from knowledge_rag.application.ingestion.assess_quality import (
    AssessExtractionQuality,
)
from knowledge_rag.domain.documents.structured_document import (
    DocumentElement,
    ElementType,
    StructuredDocument,
)


def test_counts_elements_tables_and_characters():
    document = StructuredDocument(
        title="Policy",
        elements=(
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.HEADING,
                text="Termination",
            ),
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.PARAGRAPH,
                text="Notice is required.",
            ),
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.TABLE,
                text="| Fee |\n| --- |\n| $500 |",
            ),
        ),
        page_count=1,
    )

    quality = AssessExtractionQuality().execute(document)

    assert quality.element_count == 3
    assert quality.table_count == 1
    assert quality.character_count == sum(
        len(element.text) for element in document.elements
    )
    assert quality.warnings == ()


def test_reports_empty_document():
    document = StructuredDocument(
        title="Empty",
        elements=(),
        page_count=1,
    )

    quality = AssessExtractionQuality().execute(document)

    assert quality.is_empty
    assert "No extractable text" in quality.warnings
    assert "Pages contain no extracted elements" in quality.warnings
    assert quality.has_warnings


def test_warns_when_page_count_is_unavailable():
    document = StructuredDocument(
        title="Text",
        elements=(
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.PARAGRAPH,
                text="Content",
            ),
        ),
        page_count=None,
    )

    quality = AssessExtractionQuality().execute(document)

    assert "Page count unavailable" in quality.warnings
