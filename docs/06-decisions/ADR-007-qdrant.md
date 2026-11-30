# ADR-007: Use Qdrant for Vector Storage and Similarity Search

## Status

Accepted

## Context

The system expects roughly 20 million chunks with 1,536-dimensional float32 embeddings. Raw vectors alone require about 122.88 GB, excluding indexes, payloads, replicas, and overhead.

The retrieval path needs similarity search plus filtering by tenant and access metadata.

## Decision

Use Qdrant as the dedicated vector store for embeddings, vector indexes, and retrieval payload filters.

## Alternatives

- PostgreSQL with pgvector.
- A managed vector database other than Qdrant.
- A search engine with vector support.

## Benefits

- Purpose-built similarity search and payload filtering.
- Independent scaling from PostgreSQL.
- Supports vector indexes and access-control metadata filters.
- Keeps vector retrieval replaceable behind a domain contract.

## Trade-offs

- Additional infrastructure and operational expertise.
- Metadata and vectors can become inconsistent.
- Deletes, updates, and re-indexing require coordinated workflows.
- Vector storage cost includes indexes, replicas, and payloads.

## Security implications

- Every search must include mandatory tenant and permission filters.
- Qdrant payloads must never be treated as the authoritative permission source.
- Collection access and snapshots must be restricted.

## Consequences and revisit conditions

Revisit if pgvector becomes sufficient, if managed Qdrant is preferred, or if tenant isolation requires dedicated collections or deployments.
