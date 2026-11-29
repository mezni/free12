import os


def generate_answer(
    query: str,
    context: list[str],
) -> str:
    if not context:
        return "I do not have enough information."

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return context[0]

    from openai import OpenAI

    client = OpenAI(api_key=api_key)

    context_text = "\n\n".join(context)

    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        instructions=(
            "Answer using only the provided context. "
            "If the answer is unavailable, say you do not "
            "have enough information."
        ),
        input=f"""
Context:
{context_text}

Question:
{query}
""",
    )

    return response.output_text
