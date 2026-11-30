# Ingestion Architecture

## Goal

Prepare and maintain organizational knowledge so it can be retrieved safely and reliably.

## Pipeline

```mermaid
flowchart TD
    Upload[Document uploaded] --> Validate[Validate document]
    Validate -->|invalid| Reject[Reject document]
    Validate -->|valid| Job[Create ingestion job]
    Job --> Extract[Extract content]
    Extract --> Normalize[Normalize content]
    Normalize --> Metadata[Extract metadata]
    Metadata --> Chunk[Generate chunks]
    Chunk --> Embed[Generate embeddings]
    Embed --> StoreVectors[Store vectors]
    StoreVectors --> UpdateStatus[Update document status]
    UpdateStatus --> Event[Publish DocumentIndexed event]
    Extract -->|failure| Fail[Mark ingestion failed]
    Normalize -->|failure| Fail
    Embed -->|failure| Fail
    StoreVectors -->|failure| Fail
```

## Responsibilities

| Step | Component | Responsibility |
| --- | --- | --- |
| 1 | Document API | Accept document uploads. |
| 2 | Source connectors | Connect to external knowledge sources. |
| 3 | Ingestion orchestrator | Coordinate the workflow. |
| 4 | Document parser | Extract content from the source format. |
| 5 | Normalizer | Clean and standardize content. |
| 6 | Metadata extractor | Extract ownership, tenant, permissions, and version data. |
| 7 | Chunking engine | Create meaningful chunks. |
| 8 | Embedding service | Generate vectors for chunks. |
| 9 | Vector repository | Store vectors in Qdrant. |
| 10 | Document repository | Store document metadata and status. |
| 11 | Job queue | Coordinate asynchronous processing. |

## Production concerns

- **Duplicate uploads:** Use content hashes and idempotency keys to avoid duplicate documents and chunks.
- **Embedding failures:** Retry transient failures and mark the job failed after a bounded number of attempts.
- **Source changes:** Create a new document version and re-index affected chunks.
- **Document deletion:** Remove or tombstone vectors and metadata consistently.
- **Duplicate chunks:** Associate chunks with document and version identifiers.
- **Vector traceability:** Store document ID, version, chunk ID, tenant, and permission metadata with each vector.
- **Partial failures:** Keep ingestion jobs resumable and observable.

## Open questions

- What happens when a document is uploaded twice?
- What happens when embedding generation fails midway through a document?
- What happens when the source document changes after indexing?
- What happens when a document is deleted?
- How do we prevent duplicate chunks?
- How do we know which document version produced a vector?
