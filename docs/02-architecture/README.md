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

- [Requirements](../01-discovery/requirements.md)
- [System context](system-context.md)
- [Container architecture](container-architecture.md)
- [Ingestion architecture](ingestion-architecture.md)
- [Retrieval architecture](retrieval-architecture.md)
- [RAG vs Fine-tuning](rag-vs-fine-tuning.md)
- [RAG design patterns](rag-design-patterns.md)
- [Architecture decisions](architecture-decisions.md)
- [ADR-001: Clean Architecture](../06-decisions/ADR-001-clean-architecture.md)
- [ADR-002: PostgreSQL and Qdrant](../06-decisions/ADR-002-postgresql-and-qdrant.md)
- [ADR-003: Asynchronous ingestion](../06-decisions/ADR-003-asynchronous-ingestion.md)
- [ADR-004: RAG over fine-tuning](../06-decisions/ADR-004-rag-over-fine-tuning.md)
