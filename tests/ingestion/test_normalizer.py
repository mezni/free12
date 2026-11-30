from knowledge_rag.infrastructure.ingestion.normalizer import (
    DocumentNormalizer,
)


def test_normalizes_line_endings():
    normalizer = DocumentNormalizer()

    result = normalizer.normalize("First\r\nSecond")

    assert result == "First\nSecond"


def test_collapses_excessive_blank_lines():
    normalizer = DocumentNormalizer()

    result = normalizer.normalize("First\n\n\n\nSecond")

    assert result == "First\n\nSecond"


def test_removes_null_characters():
    normalizer = DocumentNormalizer()

    result = normalizer.normalize("First\x00Second")

    assert result == "FirstSecond"


def test_empty_input_returns_empty_string():
    normalizer = DocumentNormalizer()

    assert normalizer.normalize("") == ""
