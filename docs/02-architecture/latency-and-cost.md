# Latency and Cost

## 1. Latency budget

Proposed target for p95 query latency: 5 seconds.

| Operation | Illustrative budget |
| --- | --- |
| Authentication and authorization | 100 ms |
| Query analysis | 150 ms |
| Embedding generation | 300 ms |
| Retrieval | 250 ms |
| Reranking | 400 ms |
| Context construction | 100 ms |
| LLM generation | 3,200 ms |
| Citation validation and response | 300 ms |
| **Total** | **4,800 ms** |

These are illustrative budget allocations, not measured service performance. Actual latency depends on provider, model, network, token count, and infrastructure.

## 2. Cost model

```text
C_total = C_embeddings + C_LLM + C_reranking + C_database + C_storage + C_infrastructure
```

Example: 1 million queries per month, each using 2,000 input tokens and 500 output tokens.

```text
Input tokens  = 1,000,000 × 2,000 = 2,000,000,000
Output tokens = 1,000,000 × 500   =   500,000,000
```

If the model charges `P_i` dollars per million input tokens and `P_o` dollars per million output tokens:

```text
C_LLM = 2,000 × P_i + 500 × P_o
```

Use actual provider prices when choosing a model. This formula excludes caching, retries, reranking, and embedding costs.

## 3. Cost optimization

- Cache repeated queries where permissions and freshness permit.
- Avoid embedding unchanged documents.
- Use content hashes to detect unchanged chunks.
- Reduce unnecessary context tokens.
- Use smaller models for simple query classification.
- Rerank only a bounded candidate set.
- Apply semantic caching only with strict tenant and permission isolation.
- Monitor cost per tenant and cost per successful answer.

## 4. Measurement plan

- Record latency per stage with distributed traces.
- Record token usage per query and per tenant.
- Track embedding, reranking, and generation spend separately.
- Alert when p95 latency or cost per answer exceeds budget.
- Validate budgets with load tests before setting product commitments.
