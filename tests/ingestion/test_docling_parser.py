from knowledge_rag.domain.documents.structured_document import ElementType
from knowledge_rag.infrastructure.ingestion.parsers.docling_parser import (
    DoclingParser,
)


class FakeDocument:
    name = "contract.pdf"

    def export_to_markdown(self) -> str:
        return "# Termination\n\nNotice must be provided."


class FakeResult:
    document = FakeDocument()


class FakeConverter:
    def __init__(self):
        self.paths = []

    def convert(self, path: str) -> FakeResult:
        self.paths.append(path)
        return FakeResult()


def test_adapts_docling_output_to_structured_document():
    converter = FakeConverter()

    result = DoclingParser(converter=converter).parse(b"pdf-bytes")

    assert converter.paths[0].endswith(".pdf")
    assert result.title == "contract.pdf"
    assert result.metadata["source_format"] == "docling"
    assert result.elements[0].element_type == ElementType.HEADING
    assert result.elements[0].metadata["source_format"] == "docling"
