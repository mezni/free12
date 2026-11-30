# Knowledge RAG — System Design

## 1. Overview

Enterprise knowledge retrieval and grounded answer generation platform.

The system ingests organizational knowledge, indexes it for retrieval, enforces tenant and document permissions, and generates cited answers using an LLM.

## 2. Business problem

Employees need secure, reliable access to enterprise knowledge. A basic RAG pipeline is insufficient because the platform must support multiple tenants, large document collections, concurrent users, changing knowledge, access control, and operational reliability.

## 3. Functional requirements

- Document ingestion.
- Document processing.
- Chunking and embeddings.
- Semantic and hybrid retrieval.
- Reranking.
- Grounded answer generation.
- Citations.
- Access control.
- Evaluation.
- Observability.

See [System requirements](../01-discovery/system-requirements.md) for requirement IDs and targets.

## 4. Non-functional requirements

- Availability.
- Latency.
- Scalability.
- Reliability.
- Security.
- Maintainability.
- Cost efficiency.

## 5. Capacity planning

- Tenant count.
- Document count.
- Chunk count.
- Vector storage.
- Query throughput.
- Ingestion throughput.

See [Capacity planning](capacity-planning.md).

## 6. High-level design

The platform separates the query path from the ingestion path. Both paths use shared metadata and vector storage while scaling independently.

See [High-level design](high-level-design.md).

## 7. Low-level design

Module contracts keep application use cases independent of Qdrant, PostgreSQL, and provider SDKs.

See [Low-level design](low-level-design.md).

## 8. Ingestion architecture

Document upload, parsing, chunking, embedding, and indexing run asynchronously through a durable job queue.

See [Ingestion sequence](ingestion-sequence.md).

## 9. Retrieval architecture

Retrieval resolves tenant and permissions first, retrieves authorized candidates, reranks them, builds context, generates an answer, and validates citations.

See [Retrieval sequence](retrieval-sequence.md).

## 10. Data architecture

PostgreSQL, Qdrant, object storage, and Redis serve different responsibilities.

See [Data storage design](data-storage-design.md).

## 11. Security

Authentication, authorization, tenant isolation, and audit logging constrain access to knowledge.

- Authorization is enforced during retrieval.
- Qdrant payload filters are mandatory for tenant and access scope.
- PostgreSQL remains the source of truth for permissions.
- Prompts contain only authorized retrieved evidence.

## 12. Scalability and reliability

Query and ingestion workloads scale independently. The architecture uses timeouts, retries, circuit breakers, bulkheads, idempotency, dead-letter queues, health checks, and reconciliation.

See [Scalability and reliability](scalability-and-reliability.md).

## 13. Performance

The target is p95 query latency under 5 seconds, with an illustrative latency budget across authentication, analysis, embedding, retrieval, reranking, context construction, generation, and citation validation.

See [Latency and cost](latency-and-cost.md).

## 14. Cost

Track embedding, retrieval, reranking, generation, storage, and infrastructure costs. Optimize with caching, content hashes, bounded reranking, context limits, and model selection.

See [Latency and cost](latency-and-cost.md).

## 15. Architecture decisions

- [ADR-005: Modular monolith](../06-decisions/ADR-005-modular-monolith.md)
- [ADR-006: Object storage](../06-decisions/ADR-006-object-storage.md)
- [ADR-007: Qdrant](../06-decisions/ADR-007-qdrant.md)
- [ADR-008: PostgreSQL](../06-decisions/ADR-008-postgresql.md)
- [ADR-009: Asynchronous ingestion](../06-decisions/ADR-009-asynchronous-ingestion.md)
- [ADR-010: Multi-tenancy](../06-decisions/ADR-010-multi-tenancy.md)
- [ADR-011: Modular retrieval](../06-decisions/ADR-011-modular-retrieval.md)
- [ADR-012: Observability](../06-decisions/ADR-012-observability.md)
- [ADR-013: Caching](../06-decisions/ADR-013-caching.md)

## 16. Open questions

- Which workload assumptions require validation first?
- Which tenants need dedicated collections or deployments?
- What deletion guarantees apply to backups and replicas?
- Which retrieval and answer evaluation thresholds define release readiness?
- Which cost and latency trade-offs are acceptable for complex queries?
