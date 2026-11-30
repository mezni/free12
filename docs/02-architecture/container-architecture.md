# Container Architecture

## Purpose

The container architecture shows the major runtime containers and the Clean Architecture boundaries inside the platform.

## Diagram

```mermaid
flowchart TB
    subgraph Presentation[Presentation]
        FastAPI[FastAPI API]
        AdminAPI[Admin API]
    end

    subgraph Application[Application]
        IngestUseCases[Ingestion use cases]
        QueryUseCases[Query use cases]
        ManageUseCases[Knowledge management use cases]
    end

    subgraph Domain[Domain]
        Document[Document]
        Chunk[DocumentChunk]
        KnowledgeBase[KnowledgeBase]
        Policies[Access and retrieval policies]
    end

    subgraph Infrastructure[Infrastructure]
        Parsers[Document parsers]
        EmbeddingProviders[Embedding providers]
        VectorRepository[Qdrant vector repository]
        MetadataRepository[PostgreSQL repositories]
        Cache[Redis cache]
        LLMProviders[LLM providers]
    end

    FastAPI --> QueryUseCases
    AdminAPI --> IngestUseCases
    AdminAPI --> ManageUseCases
    IngestUseCases --> Domain
    QueryUseCases --> Domain
    ManageUseCases --> Domain
    IngestUseCases --> Parsers
    IngestUseCases --> EmbeddingProviders
    IngestUseCases --> VectorRepository
    IngestUseCases --> MetadataRepository
    QueryUseCases --> VectorRepository
    QueryUseCases --> MetadataRepository
    QueryUseCases --> Cache
    QueryUseCases --> LLMProviders
```

## Layer responsibilities

| Layer | Responsibility | Must not depend on |
| --- | --- | --- |
| Domain | Enterprise concepts and business rules. | FastAPI, Qdrant, OpenAI, LangChain. |
| Application | Coordinates use cases and orchestrates domain rules. | Concrete infrastructure implementations. |
| Infrastructure | Implements technical integrations and persistence. | Presentation concerns. |
| Presentation | Exposes APIs and request/response contracts. | Infrastructure internals. |

## Containers

| Container | Responsibility |
| --- | --- |
| FastAPI API | Exposes query and knowledge management endpoints. |
| Admin API | Supports ingestion and administration workflows. |
| Ingestion use cases | Validate, parse, chunk, embed, and index documents. |
| Query use cases | Authenticate, retrieve, rerank, build context, and generate answers. |
| Domain model | Represents documents, chunks, knowledge bases, and policies. |
| PostgreSQL | Stores metadata, tenancy, permissions, versions, and job state. |
| Qdrant | Stores vectors and supports similarity search. |
| Redis | Caches query and embedding results. |
| Worker process | Processes asynchronous ingestion jobs. |
