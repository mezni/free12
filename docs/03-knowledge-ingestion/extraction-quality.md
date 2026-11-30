# Extraction Quality

## Goal

Detect extraction problems early instead of discovering them after chunking and embedding.

Successful parsing does not guarantee successful extraction. A parser can return text while omitting table rows, misordering sections, or losing page context.

## ExtractionQuality

```python
@dataclass(frozen=True)
class ExtractionQuality:
    character_count: int
    element_count: int
    empty_element_count: int
    table_count: int
    page_count: int | None
    warnings: tuple[str, ...]
```

`AssessExtractionQuality` computes these values from a `StructuredDocument`.

| Field | Meaning |
| --- | --- |
| `character_count` | Total characters across elements. |
| `element_count` | Number of extracted elements. |
| `empty_element_count` | Elements whose text is blank. |
| `table_count` | Number of table elements. |
| `page_count` | Source page count when the format provides it. |
| `warnings` | Structural problems detected during assessment. |

## Warnings

| Warning | Trigger |
| --- | --- |
| `No extractable text` | No characters were extracted. |
| `Pages contain no extracted elements` | Pages exist but no elements were produced. |
| `Page count unavailable` | The format cannot report page counts (TXT, Markdown, DOCX, HTML). |

Warnings are structural indicators, not a semantic quality score. A document with no warnings can still have poor table or reading-order accuracy.

## Where quality is used

The `IngestDocument` use case assesses quality after parsing, section enrichment, and element normalization, and returns it with the `IngestedDocument`. Persist it with the document version so operators can inspect failed or suspicious ingestion jobs.

## Production metrics

| Metric | What it tells us |
| --- | --- |
| Text extraction coverage | How much source text was recovered. |
| OCR confidence | Confidence in recognized characters. |
| Table extraction accuracy | Whether rows and columns were preserved. |
| Reading-order accuracy | Whether content order matches the source. |
| Page attribution accuracy | Whether elements map to correct pages. |
| Heading detection accuracy | Whether section hierarchy is correct. |
| Extraction failure rate | How often parsing fails. |

## Building an evaluation set

1. Collect representative enterprise documents.
2. Produce manually verified expected structure for each.
3. Compare parser versions against the expected output.
4. Track regressions before changing production defaults.
5. Include scanned PDFs, multi-column layouts, and complex tables.

## Next

Day 8 — Document Chunking Engineering.
