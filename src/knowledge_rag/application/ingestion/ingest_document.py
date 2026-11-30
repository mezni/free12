import hashlib

from knowledge_rag.application.ingestion.models import (
    IngestDocumentCommand,
    IngestedDocument,
)
from knowledge_rag.domain.documents.entities import Document
from knowledge_rag.infrastructure.ingestion.file_validator import FileValidator
from knowledge_rag.infrastructure.ingestion.normalizer import DocumentNormalizer
from knowledge_rag.infrastructure.ingestion.parsers.factory import ParserFactory


class IngestDocument:
    def __init__(
        self,
        validator: FileValidator,
        parser_factory: ParserFactory,
        normalizer: DocumentNormalizer,
    ):
        self.validator = validator
        self.parser_factory = parser_factory
        self.normalizer = normalizer

    def execute(
        self,
        command: IngestDocumentCommand,
    ) -> IngestedDocument:
        validated = self.validator.validate(
            command.filename,
            command.content,
        )

        checksum = hashlib.sha256(command.content).hexdigest()

        parser = self.parser_factory.get_parser(validated.extension)

        parsed = parser.parse(command.content)

        normalized_text = self.normalizer.normalize(parsed.text)

        if not normalized_text:
            raise ValueError("Document contains no extractable text")

        document = Document.create(
            tenant_id=command.tenant_id,
            title=validated.filename,
            source_type=command.source_type,
        )

        return IngestedDocument(
            document_id=document.id,
            tenant_id=document.tenant_id,
            filename=validated.filename,
            checksum=checksum,
            normalized_text=normalized_text,
            page_count=parsed.page_count,
            character_count=len(normalized_text),
        )
