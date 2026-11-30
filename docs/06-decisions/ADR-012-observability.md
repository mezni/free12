# ADR-012: Use OpenTelemetry and Langfuse for Observability

## Status

Accepted

## Context

The platform must track latency, errors, retrieval quality, token usage, and cost across the query and ingestion paths. RAG failures can originate in retrieval, reranking, prompts, providers, or infrastructure.

Operational visibility must cover both distributed traces and LLM-specific behavior.

## Decision

Use OpenTelemetry for distributed traces, metrics, and structured logs, and Langfuse for LLM tracing, prompt inspection, and token/cost analysis.

## Alternatives

- Application logs only.
- A general-purpose APM vendor only.
- An LLM observability tool only.

## Benefits

- End-to-end traces connect API, retrieval, and generation.
- LLM-specific traces expose prompts, tokens, and model behavior.
- Metrics support latency and reliability targets.
- Cost can be attributed to tenants and query types.

## Trade-offs

- Two observability systems to integrate and operate.
- Additional telemetry overhead and storage cost.
- Sensitive prompt and document content must be handled carefully.

## Security implications

- Redact secrets, personal data, and unauthorized document content.
- Apply tenant-aware access controls to traces.
- Define retention periods for prompts and retrieved content.
- Audit who can view LLM traces.

## Consequences and revisit conditions

Revisit tooling when volume, cost, data residency, or integration requirements change.
