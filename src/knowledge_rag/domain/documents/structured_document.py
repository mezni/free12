from dataclasses import dataclass, field
from enum import StrEnum
from uuid import UUID


class ElementType(StrEnum):
    HEADING = "heading"
    PARAGRAPH = "paragraph"
    TABLE = "table"
    LIST = "list"
    CODE = "code"
    CAPTION = "caption"


@dataclass(frozen=True)
class DocumentElement:
    id: UUID
    element_type: ElementType
    text: str
    page_number: int | None = None
    section_title: str | None = None
    level: int | None = None
    metadata: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True)
class StructuredDocument:
    title: str
    elements: tuple[DocumentElement, ...]
    page_count: int | None
    metadata: dict[str, object] = field(default_factory=dict)

    @property
    def full_text(self) -> str:
        return "\n\n".join(element.text for element in self.elements)
