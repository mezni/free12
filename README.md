# knowledge-rag

An enterprise knowledge ingestion and retrieval system built incrementally as a practical RAG engineering lab.

The project follows a Clean Architecture direction: the **domain** defines what a document is, the **application** layer orchestrates use cases, and the **infrastructure** layer adapts files, parsers, and external systems. Ingestion is treated as a data engineering pipeline rather than a file upload operation.

## Current capabilities

- Domain model for documents, metadata, versions, structured elements, and extraction quality.
- File validation for TXT, Markdown, PDF, DOCX, and HTML.
- Parser Strategy interface with a parser Factory.
- Structure-aware parsing for PDF, DOCX, HTML, TXT, and Markdown.
- PDF page attribution, text blocks, tables, and bounding boxes.
- DOCX heading, list, caption, and table extraction in document order.
- HTML extraction that strips scripts, styles, navigation, and footers.
- Optional Docling adapter for layout-aware conversion.
- Section enrichment and conservative per-element normalization.
- Extraction quality assessment with structural warnings.
- SHA-256 content hashing for integrity and duplicate detection.
- `IngestDocument` application use case returning structured and flattened views.
- Unit and integration tests for the ingestion foundation.

## Ingestion pipeline

```text
Document Source
  → Document Intake
  → File Validation
  → Original File Storage
  → Document Registration
  → Structure-Aware Parser
  → Section Enrichment
  → Element Normalization
  → Extraction Quality Assessment
  → Metadata Extraction
  → Document Versioning
  → Normalized Structured Document
  → Handoff to Chunking
```

## Project structure

```text
src/knowledge_rag/
├── domain/documents/          # Entities, structured document, value objects
├── application/ingestion/     # Ingestion use case, models, quality assessment
├── infrastructure/ingestion/  # Validators, parsers, normalizer, enricher
├── routing/                   # Query routing baseline
├── documents.py               # Basic document loader
├── retrieval.py               # Keyword retrieval baseline
├── generator.py               # Grounded answer generation
└── main.py                    # Pipeline entry point

tests/                         # Unit and integration tests
docs/                          # Discovery, architecture, ingestion docs
data/                          # Local documents and uploads
```

## Getting started

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest -q
uv run ruff check .
uv run ruff format .
```

Docling is optional and can be installed with:

```bash
uv sync --extra docling
```

## Documentation

- [Stage 6 Summary](docs/SUMMARY.md)
- [Architecture](docs/02-architecture/README.md)
- [Ingestion Engineering](docs/03-knowledge-ingestion/README.md)
- [Architecture Decision Records](docs/06-decisions/)

## Status

Day 7 — Advanced Document Parsing & Extraction is complete. The next step is Day 8 — Document Chunking Engineering.
