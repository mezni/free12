# Advanced Document Extraction

## Objective

Preserve document structure, layout, and source information during enterprise document extraction so that downstream chunking, retrieval, and citations can rely on more than a flat string.

## Supported formats

| Format | Extension | Parser | Structure preserved |
| --- | --- | --- | --- |
| PDF | `.pdf` | `PDFParser` | Pages, text blocks, tables, bounding boxes |
| Word | `.docx` | `DOCXParser` | Headings, paragraphs, lists, captions, tables |
| HTML | `.html`, `.htm` | `HTMLParser` | Headings, paragraphs, lists, tables, code |
| Plain text | `.txt` | `TextParser` | Paragraph boundaries |
| Markdown | `.md` | `MarkdownParser` | Headings, paragraphs, lists, tables, code |
| Complex documents | varies | `DoclingParser` | Layout-aware conversion (optional) |

## Extraction architecture

```mermaid
flowchart TD
    File[Original Document] --> Validate[File Validator]
    Validate --> Factory[Parser Factory]
    Factory --> PDF[PDF Parser]
    Factory --> DOCX[DOCX Parser]
    Factory --> HTML[HTML Parser]
    Factory --> TEXT[Text / Markdown Parser]
    PDF --> Structured[StructuredDocument]
    DOCX --> Structured
    HTML --> Structured
    TEXT --> Structured
    Structured --> Section[Section Enricher]
    Section --> Normalize[Element Normalization]
    Normalize --> Quality[Extraction Quality Assessment]
    Quality --> Out[Normalized Structured Document]
```

Every parser returns the same domain model, so the application layer does not depend on a parsing library or source format.

## Structured document model

```python
@dataclass(frozen=True)
class DocumentElement:
    id: UUID
    element_type: ElementType
    text: str
    page_number: int | None = None
    section_title: str | None = None
    level: int | None = None
    metadata: dict[str, object] = field(default_factory=dict)
```

`StructuredDocument` holds the element tuple, page count, document metadata, and a `full_text` convenience property. The structured representation is canonical; `full_text` is only a flattened view.

## Structural elements

- Heading
- Paragraph
- Table
- List
- Code
- Caption

## Source metadata

- Page number
- Bounding box
- Source format
- Section title
- Heading level

## PDF extraction

The PDF parser iterates pages and extracts:

- Text blocks with page attribution.
- Discovered tables converted to Markdown with a header separator.
- Bounding boxes for later layout analysis and source highlighting.

Table bounding boxes are used to exclude overlapping text blocks, preventing the same content from appearing both as a paragraph and as a table. Elements are sorted by vertical and horizontal position to approximate reading order.

Limitations:

- Heading detection uses a text heuristic, not font-size or layout analysis.
- Multi-column reading order may be incorrect.
- Headers and footers may pollute extracted content.
- Complex tables may not be detected.

## DOCX extraction

The DOCX parser walks the document body in order so paragraphs and tables keep their original sequence. It maps Word styles to element types:

- `Heading N` → heading with level `N`.
- `Title` → heading.
- `List *` → list.
- `Caption` → caption.
- Everything else → paragraph.

Tables are converted to Markdown. `python-docx` does not provide reliable rendered page numbers, so DOCX elements have no page attribution.

## HTML extraction

The HTML parser removes `script`, `style`, `noscript`, `nav`, `footer`, `aside`, and `form` elements before extracting content. It supports headings, paragraphs, lists, tables, and code blocks, and skips nodes nested inside tables or lists to avoid duplicate content.

Tables are converted to Markdown, and the document title is read from `<title>`.

## Section enrichment

`SectionEnricher` assigns each element the nearest preceding heading as its `section_title`. This preserves parent-section context that chunking can inherit.

The initial implementation is single-level. A production version should maintain a heading stack keyed by heading level to support nested sections and breadcrumbs.

## OCR

Scanned PDFs contain images of text rather than a text layer. The text-block pass returns little or no text, so OCR is required before the normal pipeline can process them.

OCR output can contain recognition errors, such as `0` vs `O` and `1` vs `l`. For contracts and financial documents, measure extraction quality before trusting the content.

## Docling

Docling is an optional unified document conversion and extraction engine. It can improve layout-aware extraction for PDF and DOCX at the cost of additional dependencies, compute, and latency.

Installed as an optional extra:

```bash
uv sync --extra docling
```

The adapter loads Docling lazily and converts its Markdown output into a `StructuredDocument`:

```python
from knowledge_rag.infrastructure.ingestion.parsers.docling_parser import (
    DoclingParser,
)

document = DoclingParser().parse(pdf_bytes)
```

Benchmark Docling against simpler parsers on representative enterprise documents before making it the default. The current adapter is not registered in the parser factory.

## Quality evaluation

See [Extraction Quality](extraction-quality.md).

## Next

Day 8 — Document Chunking Engineering.
