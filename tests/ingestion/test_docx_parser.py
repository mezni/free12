from io import BytesIO

from docx import Document as WordDocument

from knowledge_rag.domain.documents.structured_document import ElementType
from knowledge_rag.infrastructure.ingestion.parsers.docx_parser import (
    DOCXParser,
)


def build_docx() -> bytes:
    document = WordDocument()

    document.add_heading("Termination", level=1)
    document.add_paragraph(
        "Either party may terminate this agreement with 30 days notice."
    )

    table = document.add_table(rows=2, cols=2)
    table.cell(0, 0).text = "Remaining term"
    table.cell(0, 1).text = "Fee"
    table.cell(1, 0).text = "1-6 months"
    table.cell(1, 1).text = "$500"

    buffer = BytesIO()
    document.save(buffer)

    return buffer.getvalue()


def test_extracts_paragraph_text():
    result = DOCXParser().parse(build_docx())

    paragraphs = [
        element
        for element in result.elements
        if element.element_type == ElementType.PARAGRAPH
    ]

    assert paragraphs[0].text == (
        "Either party may terminate this agreement with 30 days notice."
    )


def test_identifies_heading_styles_and_levels():
    result = DOCXParser().parse(build_docx())

    headings = [
        element
        for element in result.elements
        if element.element_type == ElementType.HEADING
    ]

    assert headings[0].text == "Termination"
    assert headings[0].level == 1


def test_extracts_tables():
    result = DOCXParser().parse(build_docx())

    tables = [
        element
        for element in result.elements
        if element.element_type == ElementType.TABLE
    ]

    assert len(tables) == 1
    assert "| Remaining term | Fee |" in tables[0].text
    assert "| 1-6 months | $500 |" in tables[0].text


def test_preserves_document_order():
    result = DOCXParser().parse(build_docx())

    assert [element.element_type for element in result.elements] == [
        ElementType.HEADING,
        ElementType.PARAGRAPH,
        ElementType.TABLE,
    ]


def test_returns_source_format():
    result = DOCXParser().parse(build_docx())

    assert result.metadata["source_format"] == "docx"
    assert result.page_count is None
