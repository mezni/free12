# ADR-002: Use PostgreSQL and Qdrant for Different Responsibilities

## Status

Accepted

## Context

Knowledge RAG needs to store transactional metadata, tenant information, permissions, document versions, ingestion state, and vector embeddings.

A single database could be stretched to handle both responsibilities, but metadata queries and similarity search have different access patterns, indexing strategies, and scaling needs.

## Decision

Use PostgreSQL and Qdrant as separate storage systems.

PostgreSQL stores:

- Document metadata.
- Tenant information.
- User permissions.
- Ingestion job status.
- Document versions.
- Authorization policies.

Qdrant stores:

- Chunk embeddings.
- Vector indexes.
- Similarity-search metadata.
- Document, version, tenant, and permission identifiers needed to filter results.

## Alternatives

- PostgreSQL with pgvector for both metadata and vectors.
- Qdrant payloads for both vectors and metadata.
- Another relational database plus another vector database.

## Consequences

Positive:

- Each system is optimized for its primary access pattern.
- Metadata and authorization remain transactional and auditable.
- Vector search can scale independently.
- Vector providers remain replaceable.

Negative:

- Two systems must be operated and backed up.
- Metadata and vectors can become inconsistent without a reliable ingestion workflow.
- Deletes and updates require coordinated handling.
- Additional operational and monitoring complexity.

## Trade-offs

We accept the operational cost of two stores to avoid coupling authorization and transactional data to a vector search engine.
