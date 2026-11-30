import pytest

from knowledge_rag.infrastructure.ingestion.file_validator import (
    FileValidationError,
    FileValidator,
)


def test_accepts_valid_text_file():
    validator = FileValidator()

    result = validator.validate(
        "policy.txt",
        b"Refunds are allowed within 30 days.",
    )

    assert result.filename == "policy.txt"
    assert result.extension == ".txt"


def test_rejects_unsupported_extension():
    validator = FileValidator()

    with pytest.raises(FileValidationError):
        validator.validate("script.exe", b"content")


def test_rejects_empty_file():
    validator = FileValidator()

    with pytest.raises(FileValidationError):
        validator.validate("empty.txt", b"")


def test_rejects_invalid_pdf_signature():
    validator = FileValidator()

    with pytest.raises(FileValidationError):
        validator.validate("policy.pdf", b"not a pdf")


def test_accepts_docx_file():
    validator = FileValidator()

    result = validator.validate("policy.docx", b"PK\x03\x04content")

    assert result.extension == ".docx"
    assert result.content_type == (
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )


def test_rejects_invalid_docx_signature():
    validator = FileValidator()

    with pytest.raises(FileValidationError):
        validator.validate("policy.docx", b"not a docx")


def test_accepts_html_file():
    validator = FileValidator()

    result = validator.validate("policy.html", b"<html></html>")

    assert result.extension == ".html"
    assert result.content_type == "text/html"
