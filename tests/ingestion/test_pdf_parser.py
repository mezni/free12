import pymupdf

from knowledge_rag.domain.documents.structured_document import ElementType
from knowledge_rag.infrastructure.ingestion.parsers.pdf_parser import (
    PDFParser,
)


def build_pdf() -> bytes:
    document = pymupdf.open()

    first = document.new_page()
    first.insert_text((72, 72), "Termination", fontsize=20)
    first.insert_text(
        (72, 160),
        "Either party may terminate this agreement with 30 days notice.",
    )

    second = document.new_page()
    second.insert_text((72, 72), "Payment Terms", fontsize=20)
    second.insert_text(
        (72, 160),
        "Payment is due within 30 days.",
    )

    content = document.tobytes()
    document.close()

    return content


class FakeTable:
    def extract(self):
        return [
            ["Remaining term", "Fee"],
            ["1-6 months", "$500"],
        ]


def test_attributes_elements_to_pages():
    result = PDFParser().parse(build_pdf())

    termination = next(
        element for element in result.elements if element.text == "Termination"
    )
    payment = next(
        element for element in result.elements if element.text == "Payment Terms"
    )

    assert termination.page_number == 1
    assert payment.page_number == 2
    assert result.page_count == 2


def test_classifies_short_title_as_heading():
    result = PDFParser().parse(build_pdf())

    termination = next(
        element for element in result.elements if element.text == "Termination"
    )

    assert termination.element_type == ElementType.HEADING


def test_preserves_bounding_box_metadata():
    result = PDFParser().parse(build_pdf())

    element = result.elements[0]

    assert element.metadata["source_format"] == "pdf"
    assert len(element.metadata["bbox"]) == 4


def test_formats_pdf_table_as_markdown():
    table_text = PDFParser._table_to_text(FakeTable())

    assert table_text == (
        "| Remaining term | Fee |\n| --- | --- |\n| 1-6 months | $500 |"
    )


def test_detects_blocks_inside_tables():
    assert PDFParser._block_inside_tables(
        (10.0, 10.0, 20.0, 20.0),
        [(0.0, 0.0, 100.0, 100.0)],
    )
    assert not PDFParser._block_inside_tables(
        (200.0, 200.0, 210.0, 210.0),
        [(0.0, 0.0, 100.0, 100.0)],
    )
