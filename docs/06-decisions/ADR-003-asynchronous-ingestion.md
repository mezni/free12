# ADR-003: Process Document Ingestion Asynchronously

## Status

Accepted

## Context

Document ingestion can take seconds or minutes per document, depending on file size, parsing complexity, chunk count, and embedding provider latency.

Processing ingestion synchronously inside an HTTP request would create slow responses, timeouts, and fragile retries. It would also make it difficult to scale ingestion independently from query traffic.

## Decision

Process document ingestion asynchronously with background workers.

The API accepts a document, validates it, creates an ingestion job, and returns the job identifier. A worker queue processes the job through parsing, normalization, chunking, embedding, and indexing. Job state is stored in PostgreSQL and exposed through the API.

## Alternatives

- Synchronous ingestion inside the upload request.
- Batch-only offline ingestion.
- Serverless functions for every ingestion step.

## Consequences

Positive:

- Upload requests return quickly.
- Ingestion can scale independently from query traffic.
- Failures can be retried without blocking users.
- Long-running jobs can be observed and resumed.
- Expensive embedding work can be rate-limited and scheduled.

Negative:

- The system needs a queue, workers, and job-status tracking.
- Users need an asynchronous status workflow.
- Partial failures and duplicate jobs must be handled.
- Operational complexity increases.

## Trade-offs

We accept additional infrastructure and workflow complexity to keep ingestion reliable, observable, and independent from the interactive query path.
