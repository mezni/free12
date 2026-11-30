# Stage 6 — RAG & Knowledge Engineering

Project: `knowledge-rag`

## Day 1 — RAG Fundamentals

**Format:** Learning + practical lab

**Objective:** Understand why LLMs need external knowledge and implement a minimal RAG pipeline without LangChain.

### Key concepts

- RAG retrieves relevant context first, then asks an LLM to generate an answer grounded in that context.
- Traditional LLMs rely on pretrained knowledge; RAG adds private, current, and citable enterprise knowledge.
- Two workflows:
  - Offline ingestion: load → parse → chunk → embed → store.
  - Online query: query → embed → retrieve → build context → generate → respond.
- Core concepts: knowledge base, document, chunk, embedding, vector database, similarity search, retriever, context window, grounded generation, and reranking.

### Lab outcome

Built a minimal pipeline:

1. `documents.py` loads and splits `data/documents.txt`.
2. `retrieval.py` ranks documents using keyword overlap.
3. `generator.py` sends retrieved context to an LLM.
4. `main.py` connects the pipeline.
5. `tests/test_retrieval.py` covers retrieval behavior.

### Limitations

Keyword matching has no semantic understanding, synonym detection, embedding model, relevance calibration, or advanced ranking. It is a baseline for later iterations.

### Status

In progress.

## Day 2 — RAG Architecture & Design Patterns

**Format:** Learning + architecture lab

**Objective:** Design a scalable, secure RAG architecture and document key decisions.

### Key concepts

- Enterprise RAG requirements include scale, tenancy, permissions, freshness, multiple providers, latency, and cost.
- Three architecture patterns:
  - Naive RAG: simple load → chunk → embed → retrieve → generate.
  - Advanced RAG: query rewriting and expansion, hybrid search, metadata filtering, reranking, context compression, parent-child retrieval, and citations.
  - Modular RAG: independently composable retrieval, ranking, context, generation, and evaluation modules.
- Clean Architecture layers: domain, application, infrastructure, and presentation.
- Design patterns: pipeline, strategy, adapter, repository, factory, chain of responsibility, observer, CQRS, saga, and outbox.
- Authorization must be applied during retrieval, before content reaches the LLM.

### Architecture baseline

- Clean, modular architecture.
- PostgreSQL for metadata and transactional data.
- Qdrant for vectors and similarity search.
- Redis for caching.
- OpenAI as the initial embedding and LLM provider.
- Asynchronous background processing for ingestion.
- FastAPI for APIs.
- Ragas for evaluation.
- Langfuse and OpenTelemetry for observability.
- Docker for deployment.

### Lab outcome

Created:

- `docs/01-discovery/requirements.md`
- `docs/02-architecture/README.md`
- `docs/02-architecture/system-context.md`
- `docs/02-architecture/container-architecture.md`
- `docs/02-architecture/ingestion-architecture.md`
- `docs/02-architecture/retrieval-architecture.md`
- `docs/02-architecture/architecture-decisions.md`
- `docs/06-decisions/ADR-001-clean-architecture.md`
- `docs/06-decisions/ADR-002-postgresql-and-qdrant.md`
- `docs/06-decisions/ADR-003-asynchronous-ingestion.md`

### Trade-offs

The architecture introduces more components, interfaces, and operational complexity in exchange for maintainability, extensibility, security, and independent scaling.

### Status

In progress.

## Day 3 — RAG vs Fine-tuning

**Format:** Learning + architecture lab

**Objective:** Decide when to use RAG, fine-tuning, or both, and document the choice for `knowledge-rag`.

### Key concepts

- RAG primarily changes the information available to the model.
- Fine-tuning primarily changes how the model behaves.
- RAG suits frequently changing, private, cited knowledge and document-level access control.
- Fine-tuning suits specialized task behavior when high-quality labeled examples exist and prompting is insufficient.
- RAG and fine-tuning are independent decisions and can be combined.
- Fine-tuning does not replace a searchable, frequently changing knowledge base.
- Parameter-efficient options include LoRA and QLoRA.
- Neither approach guarantees correctness or eliminates hallucinations.

### Decision

Use RAG with a pretrained foundation model for the initial release. Defer fine-tuning until evaluation shows a measurable need for specialized behavior.

### Lab outcome

Created:

- `docs/02-architecture/rag-vs-fine-tuning.md`
- `docs/06-decisions/ADR-004-rag-over-fine-tuning.md`

### Trade-offs

Advantages include dynamic knowledge updates, source citations, no retraining for document changes, and separation of knowledge from model behavior. Disadvantages include retrieval latency, vector database infrastructure, ingestion complexity, and answer quality depending on retrieval.

## Day 4 — RAG Design Patterns

**Format:** Learning + architecture lab

**Objective:** Understand RAG design patterns and implement baseline adaptive query routing.

### Key concepts

- Naive RAG is the simple retrieve-then-generate baseline.
- Advanced RAG adds query rewriting, expansion, hybrid retrieval, filtering, reranking, and context compression.
- Modular RAG separates query, retrieval, ranking, generation, and evaluation modules.
- Corrective RAG evaluates retrieved evidence and can retry or refuse.
- Adaptive RAG classifies queries and selects a retrieval strategy.
- Agentic RAG lets an agent plan and control retrieval steps.
- Multi-hop RAG chains evidence across multiple retrieval steps.
- Patterns can be combined, and the simplest pattern that meets the requirement should be preferred.

### Lab outcome

Created:

- `src/knowledge_rag/routing/__init__.py`
- `src/knowledge_rag/routing/query_router.py`
- `tests/test_query_router.py`
- `docs/02-architecture/rag-design-patterns.md`

The router classifies queries as `SIMPLE`, `EXACT`, `COMPARISON`, or `MULTI_HOP` and selects `semantic`, `keyword`, `multi_document`, or `multi_hop` retrieval strategies.

### Trade-offs

Rule-based routing is simple and deterministic but not intelligent. Agentic and corrective patterns are more flexible but add cost, latency, and complexity. Additional modules improve extensibility but require more interfaces and tests.

### Status

In progress.
