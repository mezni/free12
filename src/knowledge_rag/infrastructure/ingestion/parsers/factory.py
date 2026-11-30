from knowledge_rag.infrastructure.ingestion.parsers.base import DocumentParser
from knowledge_rag.infrastructure.ingestion.parsers.markdown_parser import (
    MarkdownParser,
)
from knowledge_rag.infrastructure.ingestion.parsers.pdf_parser import PDFParser
from knowledge_rag.infrastructure.ingestion.parsers.text_parser import TextParser


class ParserFactory:
    def __init__(self):
        self._parsers: dict[str, DocumentParser] = {
            ".txt": TextParser(),
            ".md": MarkdownParser(),
            ".pdf": PDFParser(),
        }

    def get_parser(self, extension: str) -> DocumentParser:
        try:
            return self._parsers[extension.lower()]
        except KeyError as exc:
            raise ValueError(f"No parser registered for {extension}") from exc
