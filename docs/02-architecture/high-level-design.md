# High-Level Design

## 1. Overview

The high-level design separates the query path from the ingestion path. Both paths share PostgreSQL and Qdrant, while object storage keeps original documents and derived artifacts.

## 2. Architecture diagram

```mermaid
flowchart LR
    subgraph Clients[Clients]
        Web[Web Application]
        Admin[Admin Application]
    end

    subgraph QueryPath[Query Path]
        API[FastAPI API]
        Auth[Authentication and Authorization]
        QS[Query Service]
        QA[Query Analyzer]
        RS[Retrieval Service]
        RR[Reranking Service]
        CB[Context Builder]
        LLMG[LLM Gateway]
        AG[Answer Generator]
        CV[Citation Validator]
    end

    subgraph IngestionPath[Ingestion Path]
        IAPI[Ingestion API]
        MQ[Message Queue]
        IW[Ingestion Workers]
        DP[Document Parser]
        CE[Chunking Engine]
        ES[Embedding Service]
        OS[Object Storage]
    end

    subgraph Data[Data and Observability]
        Qdrant[(Qdrant)]
        PG[(PostgreSQL)]
        Obs[Observability]
    end

    Web --> API
    Admin --> IAPI
    API --> Auth --> QS
    QS --> QA --> RS
    RS --> Qdrant
    RS --> RR --> CB --> LLMG --> AG --> CV
    IAPI --> OS
    IAPI --> MQ --> IW
    IW --> DP --> CE --> ES
    IW --> PG
    IW --> Qdrant
    QS --> PG
    Auth --> PG
    API --> Obs
    QS --> Obs
    IW --> Obs
```

## 3. Component responsibilities

| Component | Responsibility |
| --- | --- |
| Web application | User-facing knowledge assistant. |
| Admin application | Manage tenants, documents, and configurations. |
| FastAPI | Expose application APIs. |
| Authentication | Verify user identity. |
| Authorization | Enforce tenant and document permissions. |
| Query analyzer | Classify and transform queries. |
| Retrieval service | Execute semantic and hybrid search. |
| Qdrant | Store vectors and searchable payloads. |
| PostgreSQL | Store business metadata and permissions. |
| Reranking service | Improve retrieval relevance. |
| Context builder | Assemble evidence within context limits. |
| LLM gateway | Route requests to model providers. |
| Citation validator | Validate references to retrieved evidence. |
| Ingestion workers | Process documents asynchronously. |
| Object storage | Store original documents and extracted artifacts. |
| Message queue | Distribute ingestion jobs. |
| Observability | Monitor traces, metrics, and logs. |

## 4. Architecture boundaries

Logical modules:

1. Identity and access management.
2. Tenant management.
3. Document management.
4. Knowledge ingestion.
5. Document processing.
6. Chunking and embedding.
7. Vector storage.
8. Retrieval.
9. Reranking.
10. Answer generation.
11. Citation management.
12. Evaluation.
13. Observability.
14. Administration.

These modules can live in one modular application with separate worker processes. Do not introduce microservices simply because the architecture contains multiple modules.

**Trade-off:** A modular monolith reduces deployment and operational complexity. Independent services become useful when workload, ownership, or scaling requirements justify the additional distributed-system complexity.
