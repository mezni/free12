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
