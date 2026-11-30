| Field | Value |
| --- | --- |
| Component/Step | Day 1 — RAG Fundamentals |
| Goal | Understand and implement basic RAG |
| Problem | LLMs cannot inherently access private enterprise knowledge |
| Solution | Retrieve relevant documents and provide them as LLM context |
| Trade-offs | Keyword matching is simple but lacks semantic understanding |
| Status | In progress |

| Field | Value |
| --- | --- |
| Component/Step | Day 2 — RAG Architecture |
| Goal | Design enterprise RAG architecture |
| Problem | Basic RAG cannot satisfy enterprise requirements |
| Solution | Modular architecture with independent ingestion and retrieval |
| Trade-offs | More components and complexity, better extensibility |
| Status | In progress |

| Field | Value |
| --- | --- |
| Component/Step | Day 3 — RAG vs Fine-tuning |
| Goal | Decide between RAG, fine-tuning, or both |
| Problem | Knowledge freshness and specialized behavior are different requirements |
| Solution | Use RAG with a pretrained model; defer fine-tuning until evaluation justifies it |
| Trade-offs | Retrieval latency and infrastructure vs dynamic knowledge and citations |
| Status | In progress |

| Field | Value |
| --- | --- |
| Component/Step | Day 4 — RAG Design Patterns |
| Goal | Understand and implement adaptive RAG design patterns |
| Problem | A single retrieval strategy cannot handle every query type |
| Solution | Classify queries and select a matching retrieval strategy |
| Trade-offs | Rule-based routing is simple but not intelligent; more patterns increase complexity |
| Status | In progress |

## Day 5 — RAG System Design

### Component / Step

Enterprise RAG System Design

### Goal

Define a scalable, secure, and reliable architecture for knowledge-rag.

### Problem / Friction

A basic RAG pipeline does not address enterprise requirements such as multi-tenancy, access control, asynchronous ingestion, fault tolerance, capacity planning, and operational cost.

### Solution

Designed:

- Functional and non-functional requirements
- Capacity planning assumptions
- High-level architecture
- Low-level component contracts
- Ingestion and retrieval workflows
- PostgreSQL and Qdrant data architecture
- Multi-tenancy strategy
- Scalability and reliability patterns
- Latency and cost models
- Architecture Decision Records

### Trade-offs

- Modular monolith instead of premature microservices.
- PostgreSQL for transactional metadata.
- Qdrant for vector retrieval.
- Object storage for original documents.
- Asynchronous ingestion to isolate processing workloads.
- Shared infrastructure with enforced tenant isolation.

### Next Step

Stage 6 — Day 6: Knowledge Ingestion Engineering.
