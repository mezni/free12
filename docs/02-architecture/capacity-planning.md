# Capacity Planning

## 1. Planning baseline

| Metric | Assumption |
| --- | --- |
| Tenants | 100 |
| Documents per tenant | 10,000 |
| Total documents | 1,000,000 |
| Average chunks per document | 20 |
| Total chunks | 20,000,000 |
| Average query volume | 10 queries/second |
| Peak query volume | 50 queries/second |
| Average document size | 500 KB |

These numbers are planning assumptions. A real architecture must validate them through stakeholder interviews and workload measurements.

## 2. Vector storage estimate

Assumptions:

- 20 million chunks.
- Embedding dimension: 1,536.
- Each vector element: 4 bytes (float32).

```text
20,000,000 × 1,536 × 4 = 122.88 GB
```

Raw vector storage estimate: **122.88 GB**.

This excludes vector indexes, payload indexes, metadata, replicas, and database overhead. Actual Qdrant storage will be higher.

## 3. Document storage estimate

```text
1,000,000 × 500 KB = 500 GB
```

Use object storage for original documents rather than storing binaries directly in PostgreSQL.

## 4. Ingestion throughput estimate

To process one million documents in 24 hours:

```text
1,000,000 / 86,400 ≈ 11.6 documents/second
```

This is an average rate. Peak ingestion capacity must account for backlogs, retries, document complexity, parsing cost, and embedding provider rate limits.

## 5. Scaling implications

- Query and ingestion workloads have different resource profiles.
- Scale API, query, ingestion, embedding, and vector-store capacity independently.
- Budget for replication and index overhead in Qdrant.
- Use object storage for durable document binaries and extracted artifacts.
- Monitor embedding provider quotas before sizing ingestion workers.
- Validate peak concurrency, context sizes, and reranking candidate counts with load tests.

## 6. Open questions

- How many documents change per day?
- What is the largest document size?
- What are the embedding provider rate limits?
- How many replicas are required for the availability target?
- How much history and version data must be retained?
