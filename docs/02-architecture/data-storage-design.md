# Data Storage Design

## 1. Storage responsibilities

| Data | Storage | Reason |
| --- | --- | --- |
| Original files | Object storage | Durable binary storage. |
| Extracted text | Object storage or PostgreSQL | Depends on size and access patterns. |
| Tenant metadata | PostgreSQL | Transactional consistency. |
| Document metadata | PostgreSQL | Lifecycle and ownership. |
| Permissions | PostgreSQL | Authorization source of truth. |
| Ingestion jobs | PostgreSQL and queue | Durable job tracking and delivery. |
| Chunk metadata | PostgreSQL | Document relationships and lifecycle. |
| Embeddings | Qdrant | Similarity search. |
| Vector payload | Qdrant | Retrieval filtering and result metadata. |
| Cache | Redis | Frequently accessed, non-authoritative data. |

Qdrant payloads support efficient filtering, but PostgreSQL remains authoritative for tenant membership and document permissions.

## 2. Qdrant payload

```json
{
  "id": "chunk-uuid",
  "vector": [0.12, 0.45, 0.78],
  "payload": {
    "tenant_id": "tenant-uuid",
    "document_id": "document-uuid",
    "document_version_id": "version-uuid",
    "chunk_id": "chunk-uuid",
    "chunk_index": 3,
    "title": "Refund Policy",
    "source_type": "pdf",
    "access_scope": "restricted",
    "content": "Customers may request a refund...",
    "page_number": 4
  }
}
```

The vector is illustrative, not a real embedding.

## 3. Multi-tenancy strategy

| Strategy | Advantages | Disadvantages |
| --- | --- | --- |
| Shared collection with tenant filters | Lower operational overhead. | Requires rigorous filter enforcement. |
| Collection per tenant | Stronger logical separation. | More collections to manage. |
| Separate Qdrant deployment per tenant | Strong isolation. | Higher cost and operational burden. |

Initial recommendation: shared collection with mandatory tenant filters and carefully designed access-control metadata. Use stronger physical isolation where contractual, regulatory, or risk requirements demand it.

## 4. Consistency and deletion

- PostgreSQL is the source of truth for document state and authorization.
- Qdrant vectors must reference document and version identifiers.
- Deletion marks the document unavailable first, then removes vectors and artifacts.
- Reconciliation jobs detect metadata and vector drift.
- Backups and replicas require their own retention and deletion policies.

## 5. Open questions

- Which extracted text belongs in object storage versus PostgreSQL?
- Which tenants require dedicated collections or deployments?
- What is the acceptable window for eventual consistency after deletion?
- What retention period applies to versions, jobs, and traces?
