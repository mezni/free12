# ADR-001: Adopt Clean Architecture

## Status

Accepted

## Context

Knowledge RAG requires multiple independent capabilities, including document ingestion, retrieval, embedding, vector storage, and LLM generation.

We need to prevent business logic from becoming tightly coupled to external infrastructure.

## Decision

Adopt Clean Architecture with four layers:

1. Domain.
2. Application.
3. Infrastructure.
4. Presentation.

## Alternatives

- Traditional layered architecture.
- Hexagonal architecture.
- Microservices architecture.

## Consequences

Positive:

- Infrastructure implementations can be replaced.
- Business rules remain independent.
- Easier unit testing.
- Better separation of responsibilities.

Negative:

- More initial abstractions.
- Additional interfaces and dependency wiring.
- Potential overengineering for small features.

## Trade-offs

We accept additional structural complexity to support long-term maintainability.
