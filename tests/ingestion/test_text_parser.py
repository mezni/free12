import pytest

from knowledge_rag.infrastructure.ingestion.parsers.text_parser import (
    TextParser,
)


def test_extracts_text():
    parser = TextParser()

    result = parser.parse(b"Refunds are allowed within 30 days.")

    assert result.text == "Refunds are allowed within 30 days."


def test_rejects_invalid_utf8():
    parser = TextParser()

    with pytest.raises(UnicodeDecodeError):
        parser.parse(b"\xff\xfe\xfa")
