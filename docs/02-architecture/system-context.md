# System Context

## Purpose

The system context shows the actors, the knowledge-rag platform, and the external systems it depends on.

## Diagram

```mermaid
flowchart LR
    Employee[Enterprise Employee]
    Admin[Knowledge Administrator]
    Sources[External Knowledge Sources]

    subgraph Platform[Knowledge RAG Platform]
        API[API Layer]
        Security[Security Module]
        Ingestion[Ingestion Module]
        Retrieval[Retrieval Module]
        Generation[Generation Module]
    end

    PG[(PostgreSQL)]
    Qdrant[(Qdrant)]
    Redis[(Redis)]
    LLM[LLM Provider]
    Embeddings[Embedding Provider]

    Employee --> API
    Admin --> API
    Sources --> Ingestion
    API --> Security
    Security --> Ingestion
    Security --> Retrieval
    Ingestion --> Embeddings
    Ingestion --> PG
    Ingestion --> Qdrant
    Retrieval --> PG
    Retrieval --> Qdrant
    Retrieval --> Redis
    Retrieval --> Generation
    Generation --> LLM
```

## Actors

| Actor | Responsibility |
| --- | --- |
| Enterprise employee | Asks questions and consumes grounded answers. |
| Knowledge administrator | Manages documents, knowledge bases, and ingestion jobs. |

## External systems

| System | Responsibility |
| --- | --- |
| External knowledge sources | Provide documents to ingest. |
| PostgreSQL | Stores metadata, tenancy, permissions, and job state. |
| Qdrant | Stores vectors and supports similarity search. |
| Redis | Provides caching and supporting runtime data. |
| Embedding provider | Converts text into vectors. |
| LLM provider | Generates grounded answers. |

## Key interactions

1. Administrators upload documents through the API.
2. The ingestion module parses, chunks, embeds, and indexes documents.
3. Employees submit questions through the API.
4. The security module resolves identity, tenant, and permissions.
5. The retrieval module retrieves and filters authorized content.
6. The generation module produces an answer grounded in retrieved context.
7. The response includes the answer and source citations.
