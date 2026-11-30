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

## Day 5 — RAG System Design

**Format:** Learning + architecture documentation

**Objective:** Design an enterprise-grade RAG system before implementing the knowledge ingestion engine.

### Key concepts

- Functional requirements cover ingestion, parsing, chunking, embeddings, retrieval, reranking, generation, citations, access control, lifecycle, evaluation, observability, and administration.
- Non-functional targets include 99.9% query availability, p95 latency under 5 seconds, asynchronous ingestion, tenant isolation, reliability, observability, and cost tracking.
- Capacity planning estimates 1 million documents, 20 million chunks, roughly 122.88 GB of raw vectors, roughly 500 GB of original documents, and an average ingestion rate of about 11.6 documents per second.
- The high-level design separates the query path from the ingestion path.
- The low-level design uses domain contracts so application use cases do not depend directly on Qdrant or provider SDKs.
- PostgreSQL stores authoritative metadata and permissions; Qdrant stores vectors and retrieval payloads; object storage stores original documents; Redis provides selective caching.
- Authorization is enforced during retrieval, before content reaches the LLM.
- Scalability and reliability require independent scaling, retries, circuit breakers, idempotency, dead-letter queues, health checks, and reconciliation.
- Latency and cost are budgeted per stage and optimized with caching, content hashes, bounded reranking, and context limits.

### Lab outcome

Created:

- `docs/01-discovery/system-requirements.md`
- `docs/02-architecture/system-design.md`
- `docs/02-architecture/capacity-planning.md`
- `docs/02-architecture/high-level-design.md`
- `docs/02-architecture/low-level-design.md`
- `docs/02-architecture/ingestion-sequence.md`
- `docs/02-architecture/retrieval-sequence.md`
- `docs/02-architecture/data-storage-design.md`
- `docs/02-architecture/scalability-and-reliability.md`
- `docs/02-architecture/latency-and-cost.md`
- `docs/06-decisions/ADR-005-modular-monolith.md` through `ADR-013-caching.md`

### Trade-offs

- A modular monolith avoids premature microservice complexity.
- PostgreSQL handles transactional metadata and authorization.
- Qdrant handles vector retrieval.
- Object storage handles large original documents.
- Asynchronous ingestion isolates expensive processing from queries.
- Shared infrastructure with enforced tenant isolation balances cost and security.

### Status

In progress.

## Day 6 — Knowledge Ingestion Engineering

**Format:** Learning + practical lab

**Objective:** Build the foundation of a document ingestion system that accepts enterprise documents, validates them, extracts content, normalizes metadata, tracks versions, and prepares them for chunking and embedding.

### Key concepts

- Document ingestion is a data engineering pipeline, not a file upload operation.
- A source connector retrieves documents; a parser extracts their content.
- Parsing extracts content from a format; normalization standardizes the representation without destroying structure.
- Documents preserve identity, source provenance, version history, processing status, and traceability.
- Content hashing with SHA-256 supports integrity checks and duplicate detection.
- A logical document can have multiple versions; only the active indexed version is retrievable by default.
- The ingestion application use case orchestrates validation, parsing, normalization, and domain entity creation without depending on parsing libraries.

### Lab outcome

Created:

- `src/knowledge_rag/domain/documents/`
- `src/knowledge_rag/application/ingestion/`
- `src/knowledge_rag/infrastructure/ingestion/`
- `tests/ingestion/`
- `docs/03-knowledge-ingestion/`

Implemented TXT, Markdown, and PDF parsers, a parser factory and strategy contract, file validation, normalization, SHA-256 content hashing, the `Document` domain entity, and the `IngestDocument` use case with unit and integration tests.

### Verification

- `uv run pytest -q` — 22 tests passed.
- `uv run ruff check .` — all checks passed.
- PDF ingestion verified end-to-end with page count, extracted text, and 64-character SHA-256 checksum.

### Trade-offs

- Started with three formats instead of every connector immediately.
- Used synchronous processing for the initial lab.
- Deferred database persistence and job queues.
- Preserved Markdown structure rather than flattening it.
- Used PyMuPDF for basic PDF extraction.

### Status

Complete.

## Day 7 — Advanced Document Parsing & Extraction

**Format:** Learning + practical lab

**Objective:** Upgrade the ingestion pipeline into a structure-aware extraction engine that preserves headings, paragraphs, tables, page numbers, source locations, and section context.

### Key concepts

- Plain flattened text loses hierarchy, table relationships, page attribution, and citation context.
- Every parser now returns a common `StructuredDocument` made of typed `DocumentElement` objects.
- PDF extraction preserves page numbers, text blocks, tables, bounding boxes, and approximate reading order.
- Table bounding boxes are used to avoid duplicating table text in the paragraph pass.
- DOCX extraction follows the document body order and maps Word styles to heading, list, caption, and table elements.
- HTML extraction removes scripts, styles, navigation, and footers, then preserves headings, lists, tables, and code.
- TXT and Markdown parsers were updated to the structured contract, with block-aware Markdown parsing.
- `SectionEnricher` assigns the nearest preceding heading to each element.
- `ExtractionQuality` reports structural indicators and warnings instead of assuming successful parsing means successful extraction.
- Docling is available as an optional layout-aware adapter rather than a default dependency.

### Lab outcome

Created:

- `src/knowledge_rag/domain/documents/structured_document.py`
- `src/knowledge_rag/domain/documents/extraction_quality.py`
- `src/knowledge_rag/application/ingestion/assess_quality.py`
- `src/knowledge_rag/infrastructure/ingestion/section_enricher.py`
- PDF, DOCX, HTML, TXT, Markdown, and optional Docling parsers
- `docs/03-knowledge-ingestion/advanced-document-extraction.md`
- `docs/03-knowledge-ingestion/extraction-quality.md`

Updated the parser factory, file validator, ingestion use case, ingestion models, and tests. The `IngestedDocument` now carries both the canonical `structured_document` and a flattened `normalized_text` convenience view plus `extraction_quality`.

### Verification

- `uv run pytest -q` — 55 tests passed.
- `uv run ruff check .` — all checks passed.
- DOCX and HTML ingestion verified end-to-end with section enrichment and table preservation.

### Trade-offs

- Custom parsers provide control but require maintenance.
- Docling offers unified extraction but adds heavy dependencies, so it is an optional extra.
- PDF heading classification uses basic heuristics.
- DOCX page numbers are not reliably available.
- OCR is required for scanned documents but is not implemented yet.
- Section enrichment is single-level; nested heading stacks are deferred.

### Status

Complete.
