# Supported Formats

## Initial formats

| Format | Extension | MIME type | Parser | Notes |
| --- | --- | --- | --- | --- |
| Plain text | `.txt` | `text/plain` | `TextParser` | UTF-8 with optional BOM. |
| Markdown | `.md` | `text/markdown` | `MarkdownParser` | Structure preserved for later chunking. |
| PDF | `.pdf` | `application/pdf` | `PDFParser` | Text extraction via PyMuPDF. |

## Why start with three formats

TXT, Markdown, and PDF cover the most common enterprise knowledge sources while keeping the first implementation small. Additional formats follow the same parser contract and do not change the application use case.

## Planned formats

| Format | Extension | Planned parser technology |
| --- | --- | --- |
| Word | `.docx` | `python-docx` |
| HTML | `.html` | BeautifulSoup |
| Complex PDFs | `.pdf` | Docling with OCR |
| Scanned PDFs | `.pdf` | OCR pipeline |

## Validation rules

- Filenames are required and must not be empty.
- Only supported extensions are accepted.
- Empty files are rejected.
- Files larger than 20 MB are rejected.
- PDF content must begin with the `%PDF-` signature.
- TXT and Markdown are decoded as UTF-8; invalid bytes raise an error.

## Limitations to document upstream

- A matching extension does not prove the content is safe.
- A matching PDF signature does not prove the PDF is well-formed.
- Scanned PDFs may contain images rather than extractable text.
- Tables and multi-column layouts may lose reading order.

## Hardening for production

- Enforce upload limits at the API gateway as well as in the application.
- Inspect file signatures beyond the extension.
- Scan uploads with a malware scanner.
- Run parsers in an isolated sandbox or worker pool with resource limits.
- Set parsing timeouts to protect against malicious files.
- Never trust the client-provided filename or MIME type.
