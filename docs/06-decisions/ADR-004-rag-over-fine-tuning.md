# ADR-004: Select RAG as the Primary Knowledge Architecture

## Status

Accepted

## Context

The platform must answer questions using frequently updated enterprise documents.

## Decision

Use Retrieval-Augmented Generation with a pretrained foundation model.

Do not fine-tune the model for the initial release.

## Alternatives

1. Fine-tuned model only.
2. RAG only.
3. RAG combined with fine-tuning.

## Consequences

Positive:

- Dynamic knowledge updates.
- Source traceability.
- Independent knowledge lifecycle.
- No training pipeline required initially.

Negative:

- Retrieval infrastructure is required.
- Retrieval latency affects response time.
- Poor retrieval can produce poor answers.

## Revisit Conditions

Consider fine-tuning if evaluation shows that prompt engineering cannot achieve the required behavioral consistency or task performance.
