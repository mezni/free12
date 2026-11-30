from uuid import uuid4

import pymupdf

from knowledge_rag.domain.documents.structured_document import (
    DocumentElement,
    ElementType,
    StructuredDocument,
)
from knowledge_rag.infrastructure.ingestion.parsers._table_utils import (
    rows_to_markdown,
)

_BBox = tuple[float, float, float, float]


class PDFParser:
    def parse(self, content: bytes) -> StructuredDocument:
        document = pymupdf.open(
            stream=content,
            filetype="pdf",
        )

        try:
            elements: list[DocumentElement] = []

            for page_index, page in enumerate(document):
                page_number = page_index + 1
                page_entries: list[tuple[float, float, DocumentElement]] = []
                table_boxes: list[_BBox] = []

                for table in self._find_tables(page):
                    table_text = self._table_to_text(table)

                    if not table_text.strip():
                        continue

                    table_bbox = tuple(float(value) for value in table.bbox)
                    table_boxes.append(table_bbox)

                    element = DocumentElement(
                        id=uuid4(),
                        element_type=ElementType.TABLE,
                        text=table_text,
                        page_number=page_number,
                        metadata={
                            "bbox": list(table_bbox),
                            "source_format": "pdf",
                        },
                    )

                    page_entries.append((table_bbox[1], table_bbox[0], element))

                for block in page.get_text("blocks"):
                    text = block[4].strip()

                    if not text:
                        continue

                    block_bbox = tuple(float(value) for value in block[:4])

                    if self._block_inside_tables(block_bbox, table_boxes):
                        continue

                    element = DocumentElement(
                        id=uuid4(),
                        element_type=self._classify(text),
                        text=text,
                        page_number=page_number,
                        metadata={
                            "bbox": list(block_bbox),
                            "source_format": "pdf",
                        },
                    )

                    page_entries.append((block_bbox[1], block_bbox[0], element))

                page_entries.sort(key=lambda entry: (entry[0], entry[1]))
                elements.extend(entry[2] for entry in page_entries)

            title = (document.metadata or {}).get("title") or ""

            return StructuredDocument(
                title=title.strip(),
                elements=tuple(elements),
                page_count=len(document),
                metadata={
                    "source_format": "pdf",
                    "page_count": len(document),
                },
            )
        finally:
            document.close()

    @staticmethod
    def _find_tables(page) -> list:
        try:
            return list(page.find_tables().tables)
        except (AttributeError, RuntimeError, ValueError):
            return []

    @staticmethod
    def _block_inside_tables(
        block_bbox: _BBox,
        table_boxes: list[_BBox],
    ) -> bool:
        return any(
            PDFParser._intersection_ratio(block_bbox, table_bbox) >= 0.5
            for table_bbox in table_boxes
        )

    @staticmethod
    def _intersection_ratio(block_bbox: _BBox, table_bbox: _BBox) -> float:
        block_x0, block_y0, block_x1, block_y1 = block_bbox
        table_x0, table_y0, table_x1, table_y1 = table_bbox

        intersection_x0 = max(block_x0, table_x0)
        intersection_y0 = max(block_y0, table_y0)
        intersection_x1 = min(block_x1, table_x1)
        intersection_y1 = min(block_y1, table_y1)

        if intersection_x1 <= intersection_x0 or intersection_y1 <= intersection_y0:
            return 0.0

        intersection_area = (intersection_x1 - intersection_x0) * (
            intersection_y1 - intersection_y0
        )
        block_area = max(
            (block_x1 - block_x0) * (block_y1 - block_y0),
            1e-9,
        )

        return intersection_area / block_area

    @staticmethod
    def _table_to_text(table) -> str:
        return rows_to_markdown(table.extract())

    @staticmethod
    def _classify(text: str) -> ElementType:
        lines = text.splitlines()

        if (
            len(lines) == 1
            and len(text) < 100
            and (text[:1].isdigit() or text.istitle())
        ):
            return ElementType.HEADING

        return ElementType.PARAGRAPH
