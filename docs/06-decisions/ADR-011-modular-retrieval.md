# ADR-011: Use a Modular Retrieval Pipeline

## Status

Accepted

## Context

Queries differ. A policy question needs semantic retrieval, a contract ID needs keyword retrieval, a comparison needs multiple documents, and a multi-step question may need iterative retrieval.

A single hardcoded retrieval flow would either be too weak for complex questions or too expensive for simple ones.

## Decision

Use a modular retrieval pipeline:

1. Query analysis and classification.
2. Retrieval strategy selection.
3. Semantic, keyword, hybrid, or multi-hop retrieval.
4. Access filtering during retrieval.
5. Reranking.
6. Context construction within the context budget.
7. Citation validation.

Keep each stage behind an application contract so implementations can be replaced.

## Alternatives

- A single semantic retriever for all queries.
- Agentic RAG for every query.
- A monolith that hardcodes one retrieval path.

## Benefits

- Strategy selection can match query cost and complexity.
- Components can be tested and replaced independently.
- Bounded candidate sets control latency and cost.
- Authorization remains a mandatory pipeline stage.

## Trade-offs

- More interfaces and configuration.
- Routing errors can select the wrong strategy.
- Reranking and multi-hop retrieval add latency.
- Requires evaluation of routing accuracy.

## Security implications

- Every retrieval strategy must apply the same authorization filters.
- Context construction must receive only authorized chunks.
- Agentic or multi-hop steps must not bypass permission checks.

## Consequences and revisit conditions

Revisit when routing accuracy, query distribution, or cost data shows that a simpler or more adaptive pipeline is better.
