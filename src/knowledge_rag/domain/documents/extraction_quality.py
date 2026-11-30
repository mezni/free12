from dataclasses import dataclass


@dataclass(frozen=True)
class ExtractionQuality:
    character_count: int
    element_count: int
    empty_element_count: int
    table_count: int
    page_count: int | None
    warnings: tuple[str, ...]

    @property
    def is_empty(self) -> bool:
        return self.character_count == 0

    @property
    def has_warnings(self) -> bool:
        return bool(self.warnings)
