from knowledge_rag.domain.documents.structured_document import ElementType
from knowledge_rag.infrastructure.ingestion.parsers.html_parser import (
    HTMLParser,
)

HTML = b"""
<html>
  <head>
    <title>Enterprise Policy</title>
    <style>.hidden { display: none; }</style>
    <script>alert('unwanted');</script>
  </head>
  <body>
    <nav>Navigation links</nav>
    <h1>Termination</h1>
    <p>Either party may terminate with 30 days notice.</p>
    <table>
      <tr><th>Remaining term</th><th>Fee</th></tr>
      <tr><td>1-6 months</td><td>$500</td></tr>
    </table>
    <ul><li>First item</li><li>Second item</li></ul>
    <pre>line one
line two</pre>
    <footer>Footer content</footer>
  </body>
</html>
"""


def test_extracts_title():
    result = HTMLParser().parse(HTML)

    assert result.title == "Enterprise Policy"


def test_extracts_heading_with_level():
    result = HTMLParser().parse(HTML)

    heading = next(
        element
        for element in result.elements
        if element.element_type == ElementType.HEADING
    )

    assert heading.text == "Termination"
    assert heading.level == 1


def test_extracts_table_as_markdown():
    result = HTMLParser().parse(HTML)

    table = next(
        element
        for element in result.elements
        if element.element_type == ElementType.TABLE
    )

    assert "| Remaining term | Fee |" in table.text
    assert "| 1-6 months | $500 |" in table.text


def test_extracts_lists_and_code():
    result = HTMLParser().parse(HTML)

    types = {element.element_type for element in result.elements}

    assert ElementType.LIST in types
    assert ElementType.CODE in types

    code = next(
        element
        for element in result.elements
        if element.element_type == ElementType.CODE
    )
    assert code.text == "line one\nline two"


def test_excludes_unwanted_elements():
    result = HTMLParser().parse(HTML)
    full_text = result.full_text

    assert "unwanted" not in full_text
    assert ".hidden" not in full_text
    assert "Navigation links" not in full_text
    assert "Footer content" not in full_text


def test_returns_source_format():
    result = HTMLParser().parse(HTML)

    assert result.metadata["source_format"] == "html"
    assert result.page_count is None
