# ADR-005: Start with a Modular Monolith

## Status

Accepted

## Context

The platform contains many logical modules: identity, tenant management, document management, ingestion, processing, chunking, embeddings, vector storage, retrieval, reranking, generation, citations, evaluation, observability, and administration.

The initial team and workload do not justify the operational cost of independent services. The architecture still needs clear boundaries so modules can be extracted later.

## Decision

Build a modular monolith with clear module boundaries, separate worker processes for asynchronous ingestion, and replaceable infrastructure adapters.

## Alternatives

- Microservices from the start.
- A single-layer monolith without explicit module boundaries.
- Serverless functions for every workflow.

## Benefits

- Lower deployment and operational complexity.
- Simpler local development and debugging.
- Clear module boundaries preserve a path to extraction.
- Independent ingestion workers still isolate expensive document processing.

## Trade-offs

- Modules share a deployment and release cycle.
- Poor boundary discipline can recreate a tightly coupled monolith.
- Scaling is initially coarser than with independent services.

## Security implications

- Authorization must be centralized and enforced consistently across modules.
- Worker processes must use the same tenant and permission checks as the query path.
- Shared infrastructure increases the impact of a compromised process.

## Consequences and revisit conditions

Revisit when a module has clearly different scaling needs, ownership, release cadence, or regulatory isolation requirements that justify a separate service.
