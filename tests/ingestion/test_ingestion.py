from uuid import uuid4

import pytest

from knowledge_rag.application.ingestion.assess_quality import (
    AssessExtractionQuality,
)
from knowledge_rag.application.ingestion.ingest_document import (
    IngestDocument,
)
from knowledge_rag.application.ingestion.models import (
    IngestDocumentCommand,
)
from knowledge_rag.domain.documents.structured_document import ElementType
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
from knowledge_rag.infrastructure.ingestion.section_enricher import (
    SectionEnricher,
)


def build_use_case() -> IngestDocument:
    return IngestDocument(
        validator=FileValidator(),
        parser_factory=ParserFactory(),
        normalizer=DocumentNormalizer(),
        section_enricher=SectionEnricher(),
        quality_assessor=AssessExtractionQuality(),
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
    assert result.structured_document.elements[0].element_type == (
        ElementType.PARAGRAPH
    )


def test_ingests_markdown_with_structure_and_sections():
    use_case = build_use_case()

    result = use_case.execute(
        IngestDocumentCommand(
            tenant_id=uuid4(),
            filename="policy.md",
            content=b"# Refunds\n\n- 30 days\n",
        )
    )

    elements = result.structured_document.elements

    assert elements[0].element_type == ElementType.HEADING
    assert elements[0].text == "Refunds"
    assert elements[1].element_type == ElementType.LIST
    assert elements[1].text == "30 days"
    assert elements[1].section_title == "Refunds"


def test_assesses_extraction_quality():
    use_case = build_use_case()

    result = use_case.execute(
        IngestDocumentCommand(
            tenant_id=uuid4(),
            filename="policy.md",
            content=b"# Refunds\n\nRefunds are allowed within 30 days.",
        )
    )

    assert result.extraction_quality.element_count == 2
    assert result.extraction_quality.character_count == sum(
        len(element.text) for element in result.structured_document.elements
    )
    assert result.character_count == len(result.normalized_text)
    assert "Page count unavailable" in result.extraction_quality.warnings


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
