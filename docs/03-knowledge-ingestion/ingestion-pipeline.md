# Ingestion Pipeline

## Goal

Transform raw enterprise documents into normalized documents that are ready for chunking and embedding while preserving identity and traceability.

## Stages

```mermaid
flowchart TD
    Source[Document Source] --> Intake[Document Intake]
    Intake --> Validate[File Validation]
    Validate -->|invalid| Reject[Reject and record failure]
    Validate -->|valid| Store[Store Original File]
    Store --> Register[Register Document]
    Register --> Job[Create Ingestion Job]
    Job --> Parse[Parse Content]
    Parse --> Structured[Structured Elements]
    Structured --> Section[Enrich Sections]
    Section --> Normalize[Normalize Elements]
    Normalize --> Quality[Assess Extraction Quality]
    Quality --> Metadata[Extract Metadata]
    Metadata --> Version[Create Document Version]
    Version --> Ready[Normalized Structured Document]
    Ready --> Chunk[Handoff to Chunking]
```

## Stage contracts

| Stage | Input | Output | Failure behavior |
| --- | --- | --- | --- |
| Intake | Source reference or upload | Raw bytes + filename | Reject with validation error |
| Validation | Raw bytes + filename | `ValidatedFile` | Raise `FileValidationError` |
| Original storage | Raw bytes | Object storage key | Abort job, keep upload pending |
| Registration | Tenant + title + source | `Document` entity | Abort job |
| Parsing | Validated bytes | `StructuredDocument` | Mark job failed |
| Section enrichment | Structured elements | Elements with `section_title` | Continue with warnings |
| Normalization | Element text | Normalized elements | Drop empty elements |
| Quality assessment | Structured document | `ExtractionQuality` | Record warnings, continue |
| Metadata | Structured + source data | `DocumentMetadata` | Fail if required fields missing |
| Versioning | Content checksum | `DocumentVersion` | Fail if version cannot be persisted |
| Handoff | Normalized structured document | Chunking input | Fail and retry |

## Separation of concerns

- A **source connector** retrieves documents from a system such as SharePoint or an API.
- A **parser** extracts structured content from a file format.
- The **section enricher** assigns parent-heading context to each element.
- The **normalizer** produces consistent text without discarding element types.
- The **quality assessor** reports structural extraction problems.
- The **ingestion use case** orchestrates the workflow without knowing parsing libraries.

Connectors and parsers are different responsibilities and should not be combined.

## Application orchestration

The `IngestDocument` use case coordinates:

1. Validate the file.
2. Calculate the SHA-256 checksum.
3. Select a parser from the factory.
4. Parse the content into a `StructuredDocument`.
5. Enrich elements with their parent section.
6. Normalize each element and drop empty elements.
7. Reject documents with no extractable text.
8. Assess extraction quality.
9. Create the domain `Document` entity.
10. Return an intermediate `IngestedDocument` with both the structured document and flattened text.

The returned object is not yet persisted. Production adds original file storage, repositories, ingestion job creation, transaction boundaries, queue publication, and status transitions.

## Error handling and retries

- Validation errors are terminal and do not retry.
- Transient infrastructure errors, such as storage or queue failures, are retryable.
- Parsing errors are retried a bounded number of times, then marked failed.
- Every failure records a reason for observability.
- Retries must be idempotent; use the content checksum to avoid duplicate work.

## Idempotency and duplicates

Calculate `sha256(content)` before parsing. Compare it with known versions of the same logical document:

- Identical checksum for the same document: skip reprocessing.
- Identical checksum for a different document: likely an accidental duplicate.
- Different checksum: create a new document version.

Hashes identify identical bytes, not semantically identical documents with different formatting.
