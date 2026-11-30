# ADR-013: Introduce Redis Caching Selectively

## Status

Accepted

## Context

Repeated queries, query embeddings, and other non-authoritative data can add unnecessary latency and provider cost. Caching must not violate tenant isolation or document permissions.

## Decision

Introduce Redis selectively for non-authoritative caching, including query embeddings, repeated retrieval results, and other safe hot data.

Every cache key must include the tenant and the relevant authorization context. Cache entries must have explicit expiry and invalidation rules.

## Alternatives

- No caching initially.
- In-process caches on each API instance.
- Semantic answer caching without tenant isolation.

## Benefits

- Reduced latency for repeated work.
- Lower embedding and generation cost.
- Redis can be operated independently from the primary databases.

## Trade-offs

- Another stateful dependency.
- Stale data can produce incorrect or unauthorized results.
- Invalidation becomes part of document update and deletion workflows.
- Cache misses still pay the full cost.

## Security implications

- Cache keys must include tenant and permission scope.
- Never cache an answer across tenants.
- Invalidate cached retrieval and answers when documents change or are deleted.
- Do not treat cached data as authoritative.

## Consequences and revisit conditions

Revisit caching scope when hit rates, cost data, or correctness incidents show that more or less caching is appropriate.
