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
| Cache | Redis | Query and embedding caching. | — |
| Background jobs | Celery or equivalent | Asynchronous ingestion. | [ADR-003](../06-decisions/ADR-003-asynchronous-ingestion.md) |
| Knowledge architecture | RAG with a pretrained model; defer fine-tuning | Dynamic knowledge, citations, and access control. | [ADR-004](../06-decisions/ADR-004-rag-over-fine-tuning.md) |
| Evaluation | Ragas | RAG quality evaluation. | — |
| Observability | Langfuse and OpenTelemetry | Tracing and monitoring. | — |
| Containerization | Docker | Reproducible deployment. | — |

These are initial decisions, not permanent constraints. Validate them against requirements as the project develops.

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
