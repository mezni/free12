# Supported Formats

## Supported formats

| Format | Extension | MIME type | Parser | Structure preserved |
| --- | --- | --- | --- | --- |
| Plain text | `.txt` | `text/plain` | `TextParser` | Paragraph boundaries |
| Markdown | `.md` | `text/markdown` | `MarkdownParser` | Headings, lists, tables, code |
| PDF | `.pdf` | `application/pdf` | `PDFParser` | Pages, blocks, tables, bounding boxes |
| Word | `.docx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` | `DOCXParser` | Headings, lists, tables |
| HTML | `.html`, `.htm` | `text/html` | `HTMLParser` | Headings, lists, tables, code |
| Complex documents | varies | varies | `DoclingParser` (optional) | Layout-aware conversion |

## Parser selection

`ParserFactory` maps an extension to a parser. Every parser implements the same contract and returns a `StructuredDocument`:

```python
class DocumentParser(Protocol):
    def parse(self, content: bytes) -> StructuredDocument: ...
```

Adding a new format means adding a parser and registering it in the factory. The application layer does not change.

## Planned formats

| Format | Planned approach |
| --- | --- |
| Scanned PDFs | OCR pipeline (Tesseract, PaddleOCR, or a managed service) |
| Legacy Word `.doc` | Conversion to DOCX before parsing |
| Spreadsheets | Table-aware extraction with sheet metadata |
| Email | MIME parsing with attachment extraction |

## Validation rules

- Filenames are required and must not be empty.
- Only supported extensions are accepted.
- Empty files are rejected.
- Files larger than 20 MB are rejected.
- PDF content must begin with the `%PDF-` signature.
- DOCX content must begin with the ZIP `PK\x03\x04` signature.
- TXT and Markdown are decoded as UTF-8; invalid bytes raise an error.
- HTML has no reliable signature and is validated structurally during parsing.

## Limitations to document upstream

- A matching extension does not prove the content is safe.
- A matching signature does not prove the file is well-formed.
- DOCX is a ZIP container; the signature check does not validate its internals.
- Scanned PDFs may contain images rather than extractable text.
- Tables and multi-column layouts may lose reading order.
- DOCX page numbers are not reliably available.
- Heading detection in PDFs uses a text heuristic.

## Hardening for production

- Enforce upload limits at the API gateway as well as in the application.
- Inspect file signatures beyond the extension.
- Scan uploads with a malware scanner.
- Run parsers in an isolated sandbox or worker pool with resource limits.
- Set parsing timeouts to protect against malicious files.
- Never trust the client-provided filename or MIME type.
- Sanitize HTML and strip scripts, navigation, and tracking elements.
