# Document Normalization

## Goal

Normalize extracted text into a consistent representation without destroying document structure.

## Parsing versus normalization

| Concern | Responsibility | Output |
| --- | --- | --- |
| Parsing | Extract content from a source format. | Raw extracted text and page count. |
| Normalization | Standardize representation. | Consistent normalized text. |
| Chunking | Split content for embedding. | Chunks (later stage). |

A normalized document is still a complete document. It has not been chunked.

## Normalization in the structured pipeline

Normalization runs per element rather than on one flat string. Each `DocumentElement` keeps its type, page number, heading level, section title, and metadata while only its text is normalized. Elements that normalize to empty text are dropped before the document is returned.

This preserves the distinction between a heading, a paragraph, and a table cell while still producing a consistent `full_text` view.

## Normalization rules

The `DocumentNormalizer`:

1. Returns an empty string for empty input.
2. Normalizes Windows (`\r\n`) and legacy (`\r`) line endings to `\n`.
3. Removes null characters (`\x00`).
4. Strips trailing whitespace from each line.
5. Collapses three or more blank lines into a single blank line.
6. Trims leading and trailing whitespace from the whole document.

## What is preserved

- Punctuation.
- Headings.
- Lists.
- Tables.
- Paragraph boundaries.
- Markdown syntax.

These carry semantics that improve retrieval quality, so normalization must not aggressively delete them.

## Example

Input:

```text
Refund Policy


Customers may request a refund
within 30 days.


Contact support.
```

Normalized output:

```text
Refund Policy

Customers may request a refund
within 30 days.

Contact support.
```

## Why not normalize more

Aggressive cleanup, such as removing punctuation, flattening tables, or deleting headings, can reduce retrieval quality and remove context that downstream chunking needs. Normalization should be conservative and explainable.

## Encoding

- TXT and Markdown are decoded with `utf-8-sig` to handle an optional UTF-8 byte-order mark.
- Invalid UTF-8 raises an error rather than silently corrupting content.
- PDF text is extracted by PyMuPDF and then normalized like any other text.
- DOCX text is read by `python-docx` after the ZIP container is opened.
- HTML is parsed by BeautifulSoup and decoded according to its markup.

## Failure behavior

If normalization produces no text, ingestion fails with a clear error. This usually indicates a scanned PDF, an empty document, or an extraction problem.
