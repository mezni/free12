# ADR-008: Use PostgreSQL for Metadata and Authorization

## Status

Accepted

## Context

The platform needs transactional storage for tenants, documents, versions, permissions, ingestion jobs, and configuration.

These records require consistency, relational queries, and an authoritative source for authorization decisions.

## Decision

Use PostgreSQL as the authoritative store for business metadata, tenant membership, permissions, document lifecycle, chunk relationships, and ingestion job state.

## Alternatives

- A document database for metadata.
- Store all metadata in Qdrant payloads.
- SQLite for the initial implementation.

## Benefits

- Transactional consistency for permissions and document state.
- Relational modeling for tenants, documents, versions, and chunks.
- Mature backup, replication, and operational tooling.
- Authoritative source for access-control decisions.

## Trade-offs

- Requires schema and migration management.
- Must be operated with high availability for the availability target.
- Large text or binary artifacts should not be stored directly.

## Security implications

- Permissions and tenant membership must be queryable and auditable.
- Database access must be restricted and encrypted.
- Application queries must enforce tenant scoping.
- Audit logs must not leak sensitive document content.

## Consequences and revisit conditions

Revisit if relational constraints or transactional requirements change, or if a specialized metadata store becomes necessary.
