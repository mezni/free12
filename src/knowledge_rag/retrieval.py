def retrieve_documents(
    query: str,
    documents: list[str],
    top_k: int = 2,
) -> list[str]:

    query_words = set(query.lower().split())

    scored_documents = []

    for document in documents:
        document_words = set(document.lower().split())

        score = len(query_words.intersection(document_words))

        scored_documents.append((score, document))

    scored_documents.sort(
        key=lambda item: item[0],
        reverse=True,
    )

    return [document for score, document in scored_documents[:top_k] if score > 0]
