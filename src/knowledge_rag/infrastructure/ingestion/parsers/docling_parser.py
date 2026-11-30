import tempfile
from dataclasses import replace
from pathlib import Path

from knowledge_rag.domain.documents.structured_document import (
    StructuredDocument,
)
from knowledge_rag.infrastructure.ingestion.parsers.markdown_parser import (
    MarkdownParser,
)


class DoclingUnavailableError(RuntimeError):
    pass


class DoclingParser:
    def __init__(self, converter=None, suffix: str = ".pdf"):
        self._converter = converter
        self._suffix = suffix

    def parse(self, content: bytes) -> StructuredDocument:
        converter = self._get_converter()
        path = self._write_temp_file(content)

        try:
            result = converter.convert(str(path))
            markdown = result.document.export_to_markdown()
            title = getattr(result.document, "name", "") or ""
        finally:
            path.unlink(missing_ok=True)

        structured = MarkdownParser().parse(markdown.encode("utf-8"))

        elements = tuple(
            replace(
                element,
                metadata={
                    **element.metadata,
                    "source_format": "docling",
                },
            )
            for element in structured.elements
        )

        return StructuredDocument(
            title=str(title).strip(),
            elements=elements,
            page_count=structured.page_count,
            metadata={"source_format": "docling"},
        )

    def _get_converter(self):
        if self._converter is not None:
            return self._converter

        try:
            from docling.document_converter import DocumentConverter
        except ImportError as exc:
            raise DoclingUnavailableError(
                "Docling is not installed. Install it with: uv sync --extra docling"
            ) from exc

        self._converter = DocumentConverter()

        return self._converter

    def _write_temp_file(self, content: bytes) -> Path:
        with tempfile.NamedTemporaryFile(
            suffix=self._suffix,
            delete=False,
        ) as file:
            file.write(content)
            return Path(file.name)
