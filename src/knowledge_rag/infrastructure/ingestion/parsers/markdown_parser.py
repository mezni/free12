from knowledge_rag.infrastructure.ingestion.parsers.base import ParsedDocument


class MarkdownParser:
    def parse(self, content: bytes) -> ParsedDocument:
        text = content.decode("utf-8-sig")

        return ParsedDocument(text=text)
