# Knowledge RAG — Architecture

## 1. Purpose

Define the architecture of an enterprise-grade Retrieval-Augmented Generation platform.

## 2. Architectural goals

- Modular and maintainable architecture.
- Independent ingestion and retrieval workflows.
- Multi-tenant support.
- Document-level access control.
- Scalable document processing.
- Pluggable LLM and embedding providers.
- Observable and measurable RAG operations.

## 3. Architecture style

Clean Architecture with modular components.

## 4. Main components

- Document ingestion.
- Document processing.
- Chunking engine.
- Embedding service.
- Vector storage.
- Retrieval engine.
- Reranking engine.
- Context builder.
- Generation service.
- Citation service.
- Evaluation service.

## 5. External systems

- PostgreSQL.
- Qdrant.
- Redis.
- OpenAI.
- Langfuse.

## 6. Main workflows

- Document ingestion.
- Document update and deletion.
- Knowledge retrieval.
- Answer generation.
- RAG evaluation.

## 7. Security

- Authentication.
- Authorization.
- Tenant isolation.
- Document-level permissions.
- Prompt injection protection.

## 8. Non-functional requirements

- Scalability.
- Reliability.
- Performance.
- Observability.
- Maintainability.

## 9. Related documents

Discovery:

- [Requirements](../01-discovery/requirements.md)
- [System requirements](../01-discovery/system-requirements.md)

Architecture:

- [System design](system-design.md)
- [System context](system-context.md)
- [Capacity planning](capacity-planning.md)
- [High-level design](high-level-design.md)
- [Low-level design](low-level-design.md)
- [Container architecture](container-architecture.md)
- [Ingestion architecture](ingestion-architecture.md)
- [Ingestion sequence](ingestion-sequence.md)
- [Retrieval architecture](retrieval-architecture.md)
- [Retrieval sequence](retrieval-sequence.md)
- [Data storage design](data-storage-design.md)
- [Scalability and reliability](scalability-and-reliability.md)
- [Latency and cost](latency-and-cost.md)
- [RAG vs Fine-tuning](rag-vs-fine-tuning.md)
- [RAG design patterns](rag-design-patterns.md)
- [Architecture decisions](architecture-decisions.md)

Decision records:

- [ADR-001: Clean Architecture](../06-decisions/ADR-001-clean-architecture.md)
- [ADR-002: PostgreSQL and Qdrant](../06-decisions/ADR-002-postgresql-and-qdrant.md)
- [ADR-003: Asynchronous ingestion](../06-decisions/ADR-003-asynchronous-ingestion.md)
- [ADR-004: RAG over fine-tuning](../06-decisions/ADR-004-rag-over-fine-tuning.md)
- [ADR-005: Modular monolith](../06-decisions/ADR-005-modular-monolith.md)
- [ADR-006: Object storage](../06-decisions/ADR-006-object-storage.md)
- [ADR-007: Qdrant](../06-decisions/ADR-007-qdrant.md)
- [ADR-008: PostgreSQL](../06-decisions/ADR-008-postgresql.md)
- [ADR-009: Asynchronous ingestion](../06-decisions/ADR-009-asynchronous-ingestion.md)
- [ADR-010: Multi-tenancy](../06-decisions/ADR-010-multi-tenancy.md)
- [ADR-011: Modular retrieval](../06-decisions/ADR-011-modular-retrieval.md)
- [ADR-012: Observability](../06-decisions/ADR-012-observability.md)
- [ADR-013: Caching](../06-decisions/ADR-013-caching.md)
