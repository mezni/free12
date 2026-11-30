from dataclasses import dataclass
from uuid import UUID

from knowledge_rag.domain.documents.extraction_quality import ExtractionQuality
from knowledge_rag.domain.documents.structured_document import StructuredDocument


@dataclass(frozen=True)
class IngestDocumentCommand:
    tenant_id: UUID
    filename: str
    content: bytes
    source_type: str = "upload"


@dataclass(frozen=True)
class IngestedDocument:
    document_id: UUID
    tenant_id: UUID
    filename: str
    checksum: str
    normalized_text: str
    structured_document: StructuredDocument
    extraction_quality: ExtractionQuality
    page_count: int | None
    character_count: int
