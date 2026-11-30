# Retrieval Sequence

## 1. Goal

Answer a user question using only authorized, relevant evidence and return citations to the sources used.

## 2. Sequence diagram

```mermaid
sequenceDiagram
    actor User
    participant API as Query API
    participant Auth as Auth and Authorization
    participant Query as Query Service
    participant Retriever as Retrieval Service
    participant Vector as Qdrant
    participant Rerank as Reranking Service
    participant Context as Context Builder
    participant LLM as LLM Gateway
    participant Cite as Citation Validator

    User->>API: Ask question
    API->>Auth: Authenticate and resolve permissions
    Auth-->>API: Tenant and permissions
    API->>Query: Process question
    Query->>Query: Analyze and transform query
    Query->>Retriever: Retrieve authorized candidates
    Retriever->>Vector: Search with tenant and permission filters
    Vector-->>Retriever: Candidate chunks
    Retriever-->>Query: Authorized chunks
    Query->>Rerank: Rerank candidates
    Rerank-->>Query: Ranked chunks
    Query->>Context: Build context
    Context-->>Query: Evidence and sources
    Query->>LLM: Generate grounded answer
    LLM-->>Query: Draft answer
    Query->>Cite: Validate citations
    Cite-->>Query: Validated answer
    Query-->>API: Answer and citations
    API-->>User: Answer and citations
```

## 3. Decision points

- **No authorized results:** return insufficient evidence; do not call the LLM with unauthorized content.
- **No relevant results:** return insufficient evidence or ask for clarification.
- **Ambiguous query:** rewrite or clarify before retrieval.
- **Exact identifier:** prefer keyword retrieval.
- **Conceptual question:** prefer semantic retrieval.
- **Mixed query:** use hybrid retrieval and reranking.
- **Multi-step question:** use multi-hop retrieval with bounded steps.

## 4. Security rule

Authorization must be enforced during retrieval, before content enters the LLM context. Qdrant payload filters are mandatory and PostgreSQL remains the source of truth for tenant membership and document permissions.
