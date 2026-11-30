# ADR-009: Process Ingestion Asynchronously

## Status

Accepted

## Context

Document ingestion can take seconds or minutes per document. It depends on parsing, chunking, embedding provider latency, rate limits, and vector indexing.

The baseline requires processing one million documents in 24 hours, or about 11.6 documents per second on average, with peaks and retries.

## Decision

Process ingestion asynchronously through a durable message queue and background workers. The API stores the document, creates a job, and returns a job identifier.

This builds on [ADR-003](ADR-003-asynchronous-ingestion.md).

## Alternatives

- Synchronous ingestion inside the upload request.
- Batch-only offline ingestion.
- Serverless functions for each ingestion step.

## Benefits

- Upload requests return quickly.
- Ingestion scales independently from queries.
- Failures can be retried without blocking users.
- Job state is durable and observable.
- Embedding concurrency can be controlled against provider quotas.

## Trade-offs

- Requires a queue, workers, and job-status tracking.
- Users need an asynchronous workflow.
- Duplicate jobs and partial failures must be handled.
- Operational complexity increases.

## Security implications

- Workers must enforce tenant and document authorization metadata.
- Queue messages must not expose unnecessary document content.
- Dead-letter queues must be protected and monitored.
- Deletion and re-indexing must be coordinated across workers.

## Consequences and revisit conditions

Revisit queue technology, concurrency limits, or worker topology when throughput, provider quotas, or cost profiles change.
