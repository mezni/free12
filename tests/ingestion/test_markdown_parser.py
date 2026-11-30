from knowledge_rag.domain.documents.structured_document import ElementType
from knowledge_rag.infrastructure.ingestion.parsers.markdown_parser import (
    MarkdownParser,
)

MARKDOWN = b"""# Termination

Either party may terminate with 30 days notice.
Additional context on the same paragraph.

- First reason
- Second reason

| Remaining term | Fee |
| --- | --- |
| 1-6 months | $500 |

```text
raw code
```
"""


def test_parses_heading_with_level():
    result = MarkdownParser().parse(MARKDOWN)

    heading = next(
        element
        for element in result.elements
        if element.element_type == ElementType.HEADING
    )

    assert heading.text == "Termination"
    assert heading.level == 1


def test_joins_multiline_paragraph():
    result = MarkdownParser().parse(MARKDOWN)

    paragraph = next(
        element
        for element in result.elements
        if element.element_type == ElementType.PARAGRAPH
    )

    assert paragraph.text == (
        "Either party may terminate with 30 days notice.\n"
        "Additional context on the same paragraph."
    )


def test_parses_list_as_single_element():
    result = MarkdownParser().parse(MARKDOWN)

    list_element = next(
        element
        for element in result.elements
        if element.element_type == ElementType.LIST
    )

    assert list_element.text == "First reason\nSecond reason"


def test_parses_table_and_code_blocks():
    result = MarkdownParser().parse(MARKDOWN)

    types = [element.element_type for element in result.elements]

    assert ElementType.TABLE in types
    assert ElementType.CODE in types

    code = next(
        element
        for element in result.elements
        if element.element_type == ElementType.CODE
    )
    assert code.text == "raw code"
