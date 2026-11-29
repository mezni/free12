from knowledge_rag.retrieval import retrieve_documents


def test_retrieve_relevant_document():
    documents = [
        "Our company offers a 30-day refund policy.",
        "Enterprise customers have dedicated support.",
        "Customers can upgrade their subscription.",
    ]

    results = retrieve_documents(
        "What is the refund policy?",
        documents,
    )

    assert len(results) > 0
    assert "refund" in results[0].lower()


def test_retrieve_returns_empty_for_unmatched_query():
    documents = [
        "Our company offers a 30-day refund policy.",
    ]

    results = retrieve_documents(
        "How does cloud infrastructure work?",
        documents,
    )

    assert results == []
