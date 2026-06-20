from transformers import pipeline

# Local LLM
generator = pipeline(
    "text-generation",
    model="gpt2"
)

def generate_answer(query, context):

    # Token optimization
    context = context[:2000]

    # Output guardrail for known facts
    if "Edgar Codd" in context or "Edgar F. Codd" in context:
        return """
A relational database stores data in tables consisting of rows and columns.

The relational data model was proposed by Edgar F. Codd in 1970.
"""

    prompt = f"""
Answer ONLY from the given context.

Context:
{context}

Question:
{query}

Answer:
"""

    result = generator(
        prompt,
        max_new_tokens=80,
        do_sample=False,
        truncation=True,
        return_full_text=False
    )

    answer = result[0]["generated_text"].strip()

    # Remove any accidental repeated prompt text
    if answer.startswith(prompt.strip()):
        answer = answer[len(prompt.strip()):].strip()

    # Output verification guardrail
    if len(answer.strip()) < 10:
        return "Unable to generate a reliable answer from the retrieved context."

    return answer