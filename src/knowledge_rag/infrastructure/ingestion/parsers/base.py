from typing import Protocol

from knowledge_rag.domain.documents.structured_document import (
    StructuredDocument,
)


class DocumentParser(Protocol):
    def parse(self, content: bytes) -> StructuredDocument: ...
