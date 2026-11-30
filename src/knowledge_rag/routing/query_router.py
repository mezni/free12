from enum import StrEnum


class QueryType(StrEnum):
    SIMPLE = "simple"
    EXACT = "exact"
    COMPARISON = "comparison"
    MULTI_HOP = "multi_hop"


def classify_query(query: str) -> QueryType:
    normalized = query.lower()

    if "compare" in normalized or "difference" in normalized:
        return QueryType.COMPARISON

    if "contract number" in normalized or "contract id" in normalized:
        return QueryType.EXACT

    if "which customer" in normalized or "what customer" in normalized:
        return QueryType.MULTI_HOP

    return QueryType.SIMPLE


def select_retrieval_strategy(query: str) -> str:
    query_type = classify_query(query)

    strategies = {
        QueryType.SIMPLE: "semantic",
        QueryType.EXACT: "keyword",
        QueryType.COMPARISON: "multi_document",
        QueryType.MULTI_HOP: "multi_hop",
    }

    return strategies[query_type]
