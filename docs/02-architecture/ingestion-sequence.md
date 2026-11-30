# Ingestion Sequence

## 1. Goal

Process document upload, parsing, chunking, embedding, and indexing asynchronously while keeping the ingestion API responsive.

## 2. Sequence diagram

```mermaid
sequenceDiagram
    actor Admin
    participant API as Ingestion API
    participant DB as PostgreSQL
    participant Queue as Message Queue
    participant Worker as Ingestion Worker
    participant Store as Object Storage
    participant Parser as Document Parser
    participant Embed as Embedding Service
    participant Vector as Qdrant

    Admin->>API: Upload document
    API->>Store: Store original file
    API->>DB: Create document and ingestion job
    API->>Queue: Enqueue ingestion job
    API-->>Admin: 202 Accepted with job id
    Queue->>Worker: Deliver job
    Worker->>Store: Fetch original file
    Worker->>Parser: Parse document
    Parser-->>Worker: Text and metadata
    Worker->>Worker: Normalize and chunk content
    Worker->>Embed: Embed chunks
    Embed-->>Worker: Vectors
    Worker->>Vector: Upsert vectors and payload
    Worker->>DB: Update document version and status
    Worker-->>Queue: Acknowledge job
```

## 3. Failure handling

- Invalid documents are rejected before the job is created.
- Transient parser, embedding, or Qdrant failures are retried with backoff.
- Permanently failing jobs move to a dead-letter queue.
- Job status and errors are recorded in PostgreSQL.
- Re-indexing creates a new document version instead of mutating active vectors in place.
- Duplicate uploads are detected with content hashes and idempotency keys.

## 4. Deletion path

1. Mark the document as deleting in PostgreSQL.
2. Prevent new retrieval from the document.
3. Remove its vectors from Qdrant.
4. Delete derived artifacts from object storage.
5. Delete or expire cached content.
6. Record the deletion outcome.
7. Mark the document as deleted.
