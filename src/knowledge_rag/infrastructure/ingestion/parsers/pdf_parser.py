import pymupdf

from knowledge_rag.infrastructure.ingestion.parsers.base import ParsedDocument


class PDFParser:
    def parse(self, content: bytes) -> ParsedDocument:
        document = pymupdf.open(
            stream=content,
            filetype="pdf",
        )

        try:
            pages = [page.get_text("text") for page in document]

            return ParsedDocument(
                text="\n\n".join(pages),
                page_count=len(document),
            )
        finally:
            document.close()
