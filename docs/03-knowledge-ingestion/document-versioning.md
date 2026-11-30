# Document Versioning

## Concepts

- A **document** is the logical knowledge item, such as "Refund Policy".
- A **document version** is a specific revision of its content.

Uploading a new revision must not create an unrelated logical document. It must create a new version of the same document.

## Version model

```python
@dataclass(frozen=True)
class DocumentVersion:
    id: UUID
    document_id: UUID
    version_number: int
    checksum: str
```

## Example

```text
Refund Policy
├── Version 1: 30-day refund window (superseded)
└── Version 2: 45-day refund window (current)
```

## Versioning policy decisions

Before implementing versioning, define:

- Whether old versions remain searchable.
- Whether a new version replaces the previous version immediately.
- How a failed reprocessing affects the active version.
- How citations identify the version used to answer a question.
- How deletion applies to all versions.

## Recommended initial policy

- Keep version history in PostgreSQL.
- Make only the successfully indexed active version retrievable by default.
- Switch the active version atomically after successful processing.
- If processing fails, keep the previous active version intact.
- Store the version identifier with every chunk and vector.
- Include the version identifier in citations.

## Version lifecycle

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Processing
    Processing --> Active: indexed successfully
    Processing --> Failed: processing error
    Active --> Superseded: newer version activated
    Failed --> Processing: retry
    Superseded --> [*]
```

## Duplicate detection

- Compute `sha256(content)` for every upload.
- If the checksum matches the active version, skip reprocessing.
- If it matches an older version, treat it as a rollback candidate, not a new version.
- If it is new, create the next version number for the document.

## Deletion

Deletion applies to the logical document and all of its versions. Remove or tombstone metadata and vectors consistently, and record the deletion so it can be audited.
