# Low-Level Design

## 1. Retrieval domain contract

The application layer depends on a retrieval contract, not on Qdrant's SDK.

```python
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class RetrievalQuery:
    tenant_id: str
    user_id: str
    query: str
    top_k: int = 10


@dataclass(frozen=True)
class RetrievedChunk:
    chunk_id: str
    document_id: str
    content: str
    score: float
    metadata: dict


class Retriever(Protocol):
    async def retrieve(
        self,
        query: RetrievalQuery,
    ) -> list[RetrievedChunk]:
        ...
```

Infrastructure implements this interface:

```python
class QdrantRetriever:
    async def retrieve(
        self,
        query: RetrievalQuery,
    ) -> list[RetrievedChunk]:
        generate_query_embedding(query.query)
        apply_tenant_and_permission_filters(query)
        results = execute_vector_search(query)
        return convert_to_domain_objects(results)
```

This separation allows Qdrant or the retrieval strategy to be replaced without rewriting application use cases.

## 2. Query use case

```python
class AnswerQuestion:
    def __init__(
        self,
        retriever,
        reranker,
        context_builder,
        generator,
    ):
        self.retriever = retriever
        self.reranker = reranker
        self.context_builder = context_builder
        self.generator = generator

    async def execute(self, query):
        chunks = await self.retriever.retrieve(query)

        ranked_chunks = await self.reranker.rerank(
            query.query,
            chunks,
        )

        context = self.context_builder.build(ranked_chunks)

        return await self.generator.generate(
            question=query.query,
            context=context,
        )
```

## 3. Module contracts

| Module | Main contract |
| --- | --- |
| Retrieval | `Retriever.retrieve(RetrievalQuery) -> list[RetrievedChunk]` |
| Reranking | `Reranker.rerank(query, chunks) -> list[RetrievedChunk]` |
| Context building | `ContextBuilder.build(chunks) -> Context` |
| Generation | `Generator.generate(question, context) -> Answer` |
| Citation validation | `CitationValidator.validate(answer, chunks) -> Answer` |
| Ingestion | `IngestionJob` processed by a durable worker queue |

## 4. Retrieval result payload

```json
{
  "id": "chunk-uuid",
  "vector": [0.12, 0.45, 0.78],
  "payload": {
    "tenant_id": "tenant-uuid",
    "document_id": "document-uuid",
    "document_version_id": "version-uuid",
    "chunk_id": "chunk-uuid",
    "chunk_index": 3,
    "title": "Refund Policy",
    "source_type": "pdf",
    "access_scope": "restricted",
    "content": "Customers may request a refund...",
    "page_number": 4
  }
}
```

The vector shown is illustrative, not a real embedding.

## 5. Design rules

- Application use cases depend on domain contracts and protocols.
- Infrastructure adapters implement parsing, embedding, retrieval, persistence, and LLM access.
- Authorization fields are mandatory in retrieval queries and vector payloads.
- Domain objects do not depend on FastAPI, Qdrant, OpenAI, or LangChain.
- Errors are mapped to explicit application outcomes such as insufficient evidence or unavailable dependency.
