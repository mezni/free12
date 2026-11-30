# Metadata Strategy

## Why metadata matters

Metadata supports retrieval, filtering, access control, citations, duplicate detection, and lifecycle management. It must be established from trusted application context, never from arbitrary user input.

## Recommended fields

| Field | Purpose |
| --- | --- |
| `document_id` | Logical document identity. |
| `tenant_id` | Tenant ownership, from trusted context. |
| `version_id` | Specific document version. |
| `filename` | Original filename. |
| `title` | Human-readable title. |
| `source_type` | Upload, SharePoint, API, and so on. |
| `content_type` | Detected file type. |
| `checksum` | Content integrity and duplicate detection. |
| `page_count` | Document structure. |
| `created_at` | Document creation time. |
| `updated_at` | Latest update time. |
| `status` | Processing lifecycle state. |
| `source_uri` | Original source reference. |
| `element_type` | Heading, paragraph, table, list, code, or caption. |
| `page_number` | Page that contains the element. |
| `section_title` | Nearest preceding heading. |
| `heading_level` | Heading depth when available. |
| `bbox` | Source bounding box coordinates when available. |
| `source_format` | Format that produced the element. |
| `extraction_quality` | Structural quality indicators and warnings. |

## Element-level metadata

Every `DocumentElement` carries `page_number`, `section_title`, `level`, and a `metadata` dictionary. Parsers populate `source_format` and, where available, `bbox`. `SectionEnricher` adds `section_title`. `AssessExtractionQuality` summarises the document's structural health.

Persist element metadata with each chunk and vector so retrieval results can be filtered, traced, and cited by page and section.

## Ownership

`tenant_id` is part of the document because documents belong to a tenant. Tenant ownership must come from trusted application context, such as an authenticated session or signed service claim. It must never be accepted from an arbitrary request field.

## Content hashing

```python
import hashlib


def calculate_checksum(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()
```

Use SHA-256 to detect identical file content:

- Avoid reprocessing the same contract uploaded twice.
- Avoid duplicate embeddings and duplicate storage cost.
- Support idempotent ingestion.

Important distinction: identical hashes detect identical binary content. They do not detect semantically identical documents with different formatting or metadata.

## Metadata provenance

| Field | Trusted source |
| --- | --- |
| `tenant_id` | Authenticated session or service claim. |
| `filename` | Validated upload metadata. |
| `content_type` | Validator, derived from extension and signature checks. |
| `checksum` | Calculated by the application. |
| `source_type` | Connector or intake channel. |
| `source_uri` | Connector-provided source reference. |
| `status` | Ingestion job state machine. |

## Handling untrusted input

- Treat client-provided filenames as untrusted; strip paths and validate extensions.
- Never derive tenant or permissions from request bodies.
- Do not log full document content; log identifiers and checksums instead.
- Validate metadata before persisting it.
