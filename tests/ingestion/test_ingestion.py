from uuid import uuid4

import pytest

from knowledge_rag.application.ingestion.ingest_document import (
    IngestDocument,
)
from knowledge_rag.application.ingestion.models import (
    IngestDocumentCommand,
)
from knowledge_rag.infrastructure.ingestion.file_validator import (
    FileValidationError,
    FileValidator,
)
from knowledge_rag.infrastructure.ingestion.normalizer import (
    DocumentNormalizer,
)
from knowledge_rag.infrastructure.ingestion.parsers.factory import (
    ParserFactory,
)


def build_use_case() -> IngestDocument:
    return IngestDocument(
        validator=FileValidator(),
        parser_factory=ParserFactory(),
        normalizer=DocumentNormalizer(),
    )


def test_ingests_text_document():
    use_case = build_use_case()

    result = use_case.execute(
        IngestDocumentCommand(
            tenant_id=uuid4(),
            filename="refund-policy.txt",
            content=(b"Refunds are allowed within 30 days."),
        )
    )

    assert result.filename == "refund-policy.txt"
    assert "30 days" in result.normalized_text
    assert result.character_count > 0
    assert len(result.checksum) == 64
    assert result.page_count is None


def test_ingests_markdown_document_preserving_structure():
    use_case = build_use_case()

    result = use_case.execute(
        IngestDocumentCommand(
            tenant_id=uuid4(),
            filename="policy.md",
            content=b"# Refunds\n\n- 30 days\n",
        )
    )

    assert "# Refunds" in result.normalized_text
    assert "- 30 days" in result.normalized_text


def test_checksum_is_deterministic():
    use_case = build_use_case()
    content = b"Refunds are allowed within 30 days."

    first = use_case.execute(
        IngestDocumentCommand(
            tenant_id=uuid4(),
            filename="policy.txt",
            content=content,
        )
    )
    second = use_case.execute(
        IngestDocumentCommand(
            tenant_id=uuid4(),
            filename="policy.txt",
            content=content,
        )
    )

    assert first.checksum == second.checksum


def test_rejects_document_without_extractable_text():
    use_case = build_use_case()

    with pytest.raises(ValueError, match="no extractable text"):
        use_case.execute(
            IngestDocumentCommand(
                tenant_id=uuid4(),
                filename="blank.txt",
                content=b"   \n\n\t  ",
            )
        )


def test_rejects_invalid_document():
    use_case = build_use_case()

    with pytest.raises(FileValidationError):
        use_case.execute(
            IngestDocumentCommand(
                tenant_id=uuid4(),
                filename="malware.exe",
                content=b"content",
            )
        )
