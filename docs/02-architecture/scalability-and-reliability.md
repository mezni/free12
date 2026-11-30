# Scalability and Reliability

## 1. Failure handling

| Component | Failure | Mitigation |
| --- | --- | --- |
| LLM provider | Timeout or outage | Timeouts, retries, fallback provider. |
| Embedding provider | Rate limit | Queue, backoff, controlled concurrency. |
| Qdrant | Search unavailable | Replication, backups, health checks. |
| PostgreSQL | Database outage | HA configuration and backups. |
| Redis | Cache unavailable | Graceful degradation. |
| Worker | Process crash | Durable queue and job retries. |
| Message queue | Backlog | Monitoring, scaling, dead-letter queue. |
| Object storage | Temporary failure | Retry and durable upload references. |

## 2. Horizontal scaling

Scale query and ingestion workloads independently:

- API instances scale with concurrent requests.
- Query workers scale with retrieval and generation demand.
- Ingestion workers scale with document processing backlog.
- Embedding workers scale subject to provider quotas.
- Qdrant scales with vector count, query throughput, and index size.

## 3. Reliability patterns

1. **Timeout:** prevent indefinitely waiting for external services.
2. **Retry:** recover from transient failures.
3. **Circuit breaker:** stop repeatedly calling an unhealthy dependency.
4. **Bulkhead:** isolate resource pools and prevent cascading failures.
5. **Idempotency:** safely repeat operations.
6. **Dead-letter queue:** isolate permanently failing jobs.
7. **Health checks:** distinguish readiness from liveness.
8. **Reconciliation:** repair inconsistencies between systems.

## 4. Document deletion workflow

1. Mark the document as deleting in PostgreSQL.
2. Prevent new retrieval from the document.
3. Remove its vectors from Qdrant.
4. Delete derived artifacts from object storage.
5. Delete or expire cached content.
6. Record the deletion outcome.
7. Mark the document as deleted.

For sensitive data, define deletion guarantees and retention requirements explicitly. Backups and replicas require their own retention and deletion policies.

## 5. Operational targets

- Query API availability: 99.9%.
- Query latency: p95 under 5 seconds.
- Asynchronous ingestion with observable job state.
- No retrieval of deleted or unauthorized content.
- Alerts for queue backlog, provider errors, and storage capacity.
