# ADR-006: Store Original Documents in Object Storage

## Status

Accepted

## Context

The capacity baseline assumes one million documents with an average size of 500 KB, totaling roughly 500 GB before versions and derived artifacts.

Original documents are large binary objects. They do not need transactional queries or relational joins.

## Decision

Store original documents and large derived artifacts in object storage. Store references and metadata in PostgreSQL.

## Alternatives

- Store binaries directly in PostgreSQL.
- Store documents on a shared filesystem.
- Store documents inside the vector database.

## Benefits

- Durable, scalable binary storage.
- Keeps PostgreSQL focused on metadata and transactional data.
- Supports lifecycle policies, backups, and versioned objects.
- Avoids bloating database backups with large binaries.

## Trade-offs

- Another storage system to operate and secure.
- Metadata and object state can drift.
- Deletion requires coordinated cleanup.
- Access must be controlled through application authorization.

## Security implications

- Objects must not be publicly readable.
- Signed URLs must be short-lived and scoped.
- Encryption at rest and in transit is required.
- Retention and deletion policies must include backups and replicas.

## Consequences and revisit conditions

Revisit if object counts, sizes, access patterns, or regulatory requirements make a different storage tier or isolation model necessary.
