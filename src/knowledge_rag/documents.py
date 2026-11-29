from pathlib import Path


def load_documents(path: str) -> list[str]:
    content = Path(path).read_text(encoding="utf-8")

    documents = content.split("\n\n")

    return [document.strip() for document in documents if document.strip()]
