import pytest

from knowledge_rag.domain.documents.structured_document import ElementType
from knowledge_rag.infrastructure.ingestion.parsers.text_parser import (
    TextParser,
)


def test_extracts_paragraphs():
    parser = TextParser()

    result = parser.parse(b"First paragraph.\n\nSecond paragraph.")

    assert len(result.elements) == 2
    assert result.elements[0].text == "First paragraph."
    assert result.elements[0].element_type == ElementType.PARAGRAPH
    assert result.metadata["source_format"] == "txt"


def test_preserves_multiline_paragraph():
    parser = TextParser()

    result = parser.parse(b"Line one\nline two\n\nNext paragraph.")

    assert result.elements[0].text == "Line one\nline two"


def test_rejects_invalid_utf8():
    parser = TextParser()

    with pytest.raises(UnicodeDecodeError):
        parser.parse(b"\xff\xfe\xfa")
