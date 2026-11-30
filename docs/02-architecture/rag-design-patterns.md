# RAG Design Patterns

## 1. Why patterns matter

A single retrieve-then-generate flow is enough for simple policy questions. It is not enough when questions are complex, retrieval is noisy, sources differ, or retrieval should be skipped to save cost.

| Scenario | Problem |
| --- | --- |
| Complex questions | One retrieval operation is insufficient. |
| Poor search results | Retrieved documents may be irrelevant. |
| Ambiguous questions | The system may need clarification or query rewriting. |
| Multiple knowledge sources | The system must choose appropriate sources. |
| Multi-step questions | Evidence must be retrieved iteratively. |
| Expensive retrieval | Not every question needs the same retrieval path. |
| Incorrect answers | The system needs evidence checks and correction. |

## 2. Naive RAG

Workflow: question → query embedding → vector search → retrieved chunks → prompt → answer.

**Advantages:** simple, low complexity, easy to debug, good starting point.

**Limitations:** no query optimization, no relevance evaluation, weak handling of complex questions, generation quality depends directly on retrieval quality.

**Use when:** small knowledge bases, simple question answering, and prototypes.

## 3. Advanced RAG

Advanced RAG improves retrieval before generation.

| Component | Responsibility |
| --- | --- |
| Query rewriter | Improve the original question. |
| Query expander | Generate alternative queries. |
| Hybrid retriever | Combine semantic and keyword search. |
| Metadata filter | Restrict the search space. |
| Reranker | Reorder retrieved candidates. |
| Context compressor | Remove irrelevant information. |

**Use when:** enterprise assistants need higher retrieval precision and recall.

## 4. Modular RAG

Modular RAG separates reusable components so they can be configured and composed independently.

```text
RAG System
├── Query Module
│   ├── Query Analyzer
│   ├── Query Rewriter
│   └── Query Classifier
├── Retrieval Module
│   ├── Semantic Retrieval
│   ├── Keyword Retrieval
│   └── Hybrid Retrieval
├── Ranking Module
│   ├── Reranker
│   └── Context Compressor
├── Generation Module
│   ├── Prompt Builder
│   ├── LLM Client
│   └── Citation Builder
└── Evaluation Module
    ├── Retrieval Evaluation
    └── Answer Evaluation
```

**Use when:** the system needs replaceable retrieval, ranking, generation, and evaluation components.

## 5. Corrective RAG

Corrective RAG evaluates retrieved evidence and can trigger a corrective action when the evidence is weak.

Example flow: retrieve → evaluate relevance → expand or retry retrieval → generate or refuse.

**Use when:** poor retrieval results must be detected rather than passed directly to the generator.

## 6. Adaptive RAG

Adaptive RAG classifies the query and selects a retrieval strategy dynamically.

| Query type | Strategy |
| --- | --- |
| Simple policy question | Semantic retrieval. |
| Contract number lookup | Keyword retrieval. |
| Contract comparison | Multi-document retrieval. |
| Customer and product question | Multi-hop retrieval. |

**Use when:** query types have different retrieval needs and cost profiles.

## 7. Agentic RAG

Agentic RAG gives an agent control over planning and retrieval steps. The agent can decide what to search, when to search again, and when enough evidence exists.

**Trade-off:** flexible for complex tasks, but higher cost, latency, and unpredictability than a fixed pipeline.

**Use when:** the task genuinely requires planning or multiple tool calls, not for routine simple questions.

## 8. Multi-hop RAG

Multi-hop RAG retrieves evidence across several dependent steps.

Example: "Find the customer using Product A and identify their contract renewal date."

1. Retrieve the product-to-customer relationship.
2. Use the customer result to retrieve the relevant contract.
3. Extract the renewal date from the contract context.
4. Generate an answer with citations for each step.

**Use when:** one question requires chaining evidence from multiple records or sources.

## 9. Pattern selection

| Scenario | Recommended pattern |
| --- | --- |
| Small prototype | Naive RAG. |
| Enterprise knowledge assistant | Advanced or Modular RAG. |
| Retrieval quality is unreliable | Corrective RAG. |
| Mixed query types and cost constraints | Adaptive RAG. |
| Complex planning and tool use | Agentic RAG. |
| Evidence must be chained | Multi-hop RAG. |

Patterns can be combined. A modular system can use adaptive routing, corrective evaluation, and multi-hop retrieval where required.

## 10. knowledge-rag baseline

The Day 4 lab adds a rule-based query router:

| Query | Classification | Strategy |
| --- | --- | --- |
| What is our refund policy? | `SIMPLE` | `semantic` |
| Find contract number CT-1024 | `EXACT` | `keyword` |
| Compare two contracts | `COMPARISON` | `multi_document` |
| Which customer has Product X? | `MULTI_HOP` | `multi_hop` |

The router separates query classification from retrieval implementation. The actual retrieval strategies will be implemented in later stages.

## 11. Open questions

- Which query types need model-based classification instead of rules?
- When should the router skip retrieval entirely?
- Which relevance signals should trigger corrective retrieval?
- How do we bound agent latency and tool permissions?
- How do we evaluate routing accuracy and end-to-end answer quality?
