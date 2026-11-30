import hashlib
from dataclasses import replace

from knowledge_rag.application.ingestion.assess_quality import (
    AssessExtractionQuality,
)
from knowledge_rag.application.ingestion.models import (
    IngestDocumentCommand,
    IngestedDocument,
)
from knowledge_rag.domain.documents.entities import Document
from knowledge_rag.infrastructure.ingestion.file_validator import FileValidator
from knowledge_rag.infrastructure.ingestion.normalizer import DocumentNormalizer
from knowledge_rag.infrastructure.ingestion.parsers.factory import ParserFactory
from knowledge_rag.infrastructure.ingestion.section_enricher import (
    SectionEnricher,
)


class IngestDocument:
    def __init__(
        self,
        validator: FileValidator,
        parser_factory: ParserFactory,
        normalizer: DocumentNormalizer,
        section_enricher: SectionEnricher,
        quality_assessor: AssessExtractionQuality,
    ):
        self.validator = validator
        self.parser_factory = parser_factory
        self.normalizer = normalizer
        self.section_enricher = section_enricher
        self.quality_assessor = quality_assessor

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

        structured = parser.parse(command.content)

        structured = self.section_enricher.enrich(structured)

        normalized_elements = []

        for element in structured.elements:
            text = self.normalizer.normalize(element.text)

            if not text:
                continue

            normalized_elements.append(replace(element, text=text))

        structured = replace(
            structured,
            elements=tuple(normalized_elements),
        )

        normalized_text = structured.full_text

        if not normalized_text.strip():
            raise ValueError("Document contains no extractable text")

        quality = self.quality_assessor.execute(structured)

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
            structured_document=structured,
            extraction_quality=quality,
            page_count=structured.page_count,
            character_count=len(normalized_text),
        )
