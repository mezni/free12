from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class ParsedDocument:
    text: str
    page_count: int | None = None


class DocumentParser(Protocol):
    def parse(self, content: bytes) -> ParsedDocument: ...
