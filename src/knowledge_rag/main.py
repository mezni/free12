try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

from knowledge_rag.documents import load_documents
from knowledge_rag.generator import generate_answer
from knowledge_rag.retrieval import retrieve_documents


def main():
    if load_dotenv:
        load_dotenv()

    documents = load_documents("data/documents.txt")

    query = "What is the refund policy?"

    context = retrieve_documents(query, documents)

    if not context:
        print("No relevant documents found.")
        return

    answer = generate_answer(query, context)

    print("Question:", query)
    print("\nRetrieved context:")

    for document in context:
        print(document)

    print("\nAnswer:")
    print(answer)


if __name__ == "__main__":
    main()
