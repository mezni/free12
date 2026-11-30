from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class DocumentMetadata:
    filename: str
    content_type: str
    file_size: int
    checksum: str
    source_uri: str | None = None


@dataclass(frozen=True)
class DocumentVersion:
    id: UUID
    document_id: UUID
    version_number: int
    checksum: str
