from dataclasses import dataclass
from datetime import UTC, datetime
from enum import StrEnum
from uuid import UUID, uuid4


class DocumentStatus(StrEnum):
    PENDING = "pending"
    PROCESSING = "processing"
    READY = "ready"
    FAILED = "failed"
    DELETING = "deleting"
    DELETED = "deleted"


@dataclass
class Document:
    id: UUID
    tenant_id: UUID
    title: str
    source_type: str
    status: DocumentStatus
    created_at: datetime

    @classmethod
    def create(
        cls,
        tenant_id: UUID,
        title: str,
        source_type: str,
    ) -> "Document":
        if not title.strip():
            raise ValueError("Document title cannot be empty")

        return cls(
            id=uuid4(),
            tenant_id=tenant_id,
            title=title.strip(),
            source_type=source_type,
            status=DocumentStatus.PENDING,
            created_at=datetime.now(UTC),
        )
