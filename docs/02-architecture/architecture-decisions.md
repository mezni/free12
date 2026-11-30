# Architecture Decisions

## Baseline decisions

| Concern | Decision | Reason | Record |
| --- | --- | --- | --- |
| Architecture | Clean Architecture with modular design | Maintainability and testability. | [ADR-001](../06-decisions/ADR-001-clean-architecture.md) |
| Language | Python | Strong RAG ecosystem. | — |
| API | FastAPI | Async-friendly APIs. | — |
| Relational database | PostgreSQL | Metadata and transactional data. | [ADR-002](../06-decisions/ADR-002-postgresql-and-qdrant.md) |
| Vector database | Qdrant | Dedicated vector search. | [ADR-002](../06-decisions/ADR-002-postgresql-and-qdrant.md) |
| Embeddings | OpenAI initially | Simple baseline integration. | — |
| LLM | OpenAI initially | Simple baseline generation. | — |
| Cache | Redis | Query and embedding caching. | [ADR-013](../06-decisions/ADR-013-caching.md) |
| Background jobs | Celery or equivalent | Asynchronous ingestion. | [ADR-003](../06-decisions/ADR-003-asynchronous-ingestion.md), [ADR-009](../06-decisions/ADR-009-asynchronous-ingestion.md) |
| Knowledge architecture | RAG with a pretrained model; defer fine-tuning | Dynamic knowledge, citations, and access control. | [ADR-004](../06-decisions/ADR-004-rag-over-fine-tuning.md) |
| Evaluation | Ragas | RAG quality evaluation. | — |
| Observability | Langfuse and OpenTelemetry | Tracing and monitoring. | [ADR-012](../06-decisions/ADR-012-observability.md) |
| Containerization | Docker | Reproducible deployment. | — |

These are initial decisions, not permanent constraints. Validate them against requirements as the project develops.

## Day 5 system design decisions

| ID | Decision | Record |
| --- | --- | --- |
| ADR-005 | Start with a modular monolith. | [ADR-005](../06-decisions/ADR-005-modular-monolith.md) |
| ADR-006 | Store original documents in object storage. | [ADR-006](../06-decisions/ADR-006-object-storage.md) |
| ADR-007 | Use Qdrant for vector storage. | [ADR-007](../06-decisions/ADR-007-qdrant.md) |
| ADR-008 | Use PostgreSQL for metadata and authorization. | [ADR-008](../06-decisions/ADR-008-postgresql.md) |
| ADR-009 | Process ingestion asynchronously. | [ADR-009](../06-decisions/ADR-009-asynchronous-ingestion.md) |
| ADR-010 | Use shared infrastructure with enforced tenant isolation. | [ADR-010](../06-decisions/ADR-010-multi-tenancy.md) |
| ADR-011 | Use a modular retrieval pipeline. | [ADR-011](../06-decisions/ADR-011-modular-retrieval.md) |
| ADR-012 | Use OpenTelemetry and Langfuse for observability. | [ADR-012](../06-decisions/ADR-012-observability.md) |
| ADR-013 | Introduce Redis caching selectively. | [ADR-013](../06-decisions/ADR-013-caching.md) |

## PostgreSQL vs Qdrant

Do not confuse document metadata storage with vector storage.

| PostgreSQL | Qdrant |
| --- | --- |
| Document metadata | Embeddings |
| Tenant information | Vector indexes |
| User permissions | Similarity search |
| Ingestion job status | Vector payload metadata |
| Document versions | Nearest-neighbor retrieval |

They serve different responsibilities. PostgreSQL remains the source of truth for authorization and metadata; Qdrant provides efficient similarity search.

## Decision principles

- Keep business rules independent of infrastructure providers.
- Enforce access control before retrieval results enter the prompt.
- Treat ingestion as an asynchronous, retryable workflow.
- Prefer replaceable adapters for LLM, embedding, and vector-store providers.
- Make retrieval and generation quality measurable.
- Record decisions and revisit them when requirements change.
