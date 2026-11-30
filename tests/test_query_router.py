from knowledge_rag.routing.query_router import (
    QueryType,
    classify_query,
    select_retrieval_strategy,
)


def test_classify_simple_query():
    assert classify_query("What is our refund policy?") == QueryType.SIMPLE


def test_classify_exact_query():
    assert classify_query("Find contract number CT-1024") == QueryType.EXACT


def test_classify_comparison_query():
    assert classify_query("Compare two customer contracts") == QueryType.COMPARISON


def test_classify_multi_hop_query():
    assert classify_query("Which customer has Product X?") == QueryType.MULTI_HOP


def test_select_retrieval_strategy():
    assert select_retrieval_strategy("Find contract number CT-1024") == "keyword"
