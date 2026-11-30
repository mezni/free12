# Retrieval Architecture

## Goal

Return authorized, relevant evidence to the generation service with predictable latency and traceable sources.

## Query lifecycle

```mermaid
flowchart TD
    Question[User question] --> Authenticate[Authenticate user]
    Authenticate --> Resolve[Resolve tenant and permissions]
    Resolve --> Analyze[Analyze query]
    Analyze --> Transform[Transform or expand query]
    Transform --> Retrieve[Retrieve candidates]
    Retrieve --> Filter[Apply access filters]
    Filter -->|no authorized results| Insufficient[Return insufficient evidence]
    Filter --> Rerank[Rerank results]
    Rerank -->|no relevant results| Insufficient
    Rerank --> Context[Build context]
    Context --> Generate[Generate answer]
    Generate --> Citations[Validate citations]
    Citations --> Response[Return answer and sources]
```

## Responsibilities

| Step | Component | Responsibility |
| --- | --- | --- |
| 1 | API gateway | Authenticate requests. |
| 2 | Query service | Validate and process questions. |
| 3 | Query analyzer | Understand query intent. |
| 4 | Query transformer | Rewrite or expand queries. |
| 5 | Access control | Determine document permissions. |
| 6 | Retrieval service | Retrieve relevant chunks. |
| 7 | Reranking service | Improve relevance ordering. |
| 8 | Context builder | Assemble LLM context within the context budget. |
| 9 | LLM gateway | Communicate with LLM providers. |
| 10 | Citation service | Attach source references. |
| 11 | Response service | Return the answer and sources. |

## Design rules

1. **Authorize before retrieval output reaches the LLM.** Apply tenant and document permissions while retrieving candidates.
2. **Use the retrieval strategy that matches the query.** Exact identifiers need keyword search; conceptual questions need semantic search; mixed questions need hybrid search.
3. **Rerank candidates before context construction.** A stable first-stage retriever can produce noisy ordering.
4. **Keep context within budget.** Prefer a small number of high-quality, non-duplicated chunks.
5. **Preserve provenance.** Every chunk must carry document ID, version, and source metadata.
6. **Return insufficient evidence explicitly.** Do not ask the LLM to answer when no authorized, relevant content is found.

## Retrieval strategy selection

| User question | Retrieval strategy |
| --- | --- |
| What is the refund policy? | Semantic retrieval |
| Find contract number CT-1024 | Exact keyword retrieval |
| Compare two customer contracts | Multi-document retrieval |
| What changed in our policy? | Version-aware retrieval |
| Explain the relationship between products | Graph retrieval |

## Failure modes

- Unauthorized documents enter the candidate set.
- Semantic search misses exact identifiers or rare names.
- Keyword search misses paraphrases and synonyms.
- Reranking is performed on too many candidates and increases latency.
- Context is too large or duplicated, reducing answer quality.
- Citations reference content that was not actually used.
