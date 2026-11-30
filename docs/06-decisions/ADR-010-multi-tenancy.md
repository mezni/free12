# ADR-010: Use Shared Infrastructure with Enforced Tenant Isolation

## Status

Accepted

## Context

The baseline assumes 100 tenants. Each tenant may have different documents, users, permissions, and risk requirements.

Three common isolation models exist: shared collections with filters, collection per tenant, and separate deployments per tenant. Stronger isolation reduces cross-tenant risk but increases cost and operational burden.

## Decision

Start with shared infrastructure using mandatory tenant filters and document-level access-control metadata.

PostgreSQL remains the source of truth for tenant membership and permissions. Qdrant searches always include tenant and access filters derived from the authenticated request.

Use stronger physical isolation where contractual, regulatory, or risk requirements demand it.

## Alternatives

- Collection per tenant.
- Separate Qdrant deployment per tenant.
- Shared infrastructure without enforced tenant filters.

## Benefits

- Lower operational overhead for the initial scale.
- Efficient resource utilization.
- Centralized authorization logic.
- A clear upgrade path to stronger isolation for specific tenants.

## Trade-offs

- A filter bug can expose cross-tenant data.
- Noisy tenants can affect shared performance.
- Per-tenant deletion and compliance workflows are more complex.

## Security implications

- Tenant filters are mandatory, not optional.
- Authorization must be enforced before content enters the LLM context.
- Tests must cover cross-tenant retrieval attempts.
- Audit logs must record tenant and access decisions.

## Consequences and revisit conditions

Revisit when tenant size, contractual isolation, compliance, noisy-neighbor, or deletion requirements justify dedicated collections or deployments.
