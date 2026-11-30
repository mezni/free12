from uuid import uuid4

from knowledge_rag.domain.documents.structured_document import (
    DocumentElement,
    ElementType,
    StructuredDocument,
)


def test_full_text_combines_elements():
    document = StructuredDocument(
        title="Policy",
        elements=(
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.HEADING,
                text="Refund Policy",
            ),
            DocumentElement(
                id=uuid4(),
                element_type=ElementType.PARAGRAPH,
                text="Refunds are allowed within 30 days.",
            ),
        ),
        page_count=1,
    )

    assert document.full_text == (
        "Refund Policy\n\nRefunds are allowed within 30 days."
    )


def test_element_defaults():
    element = DocumentElement(
        id=uuid4(),
        element_type=ElementType.PARAGRAPH,
        text="Content",
    )

    assert element.page_number is None
    assert element.section_title is None
    assert element.level is None
    assert element.metadata == {}
