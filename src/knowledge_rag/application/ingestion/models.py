from dataclasses import dataclass
from uuid import UUID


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
    page_count: int | None
    character_count: int
