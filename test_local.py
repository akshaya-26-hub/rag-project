from llm import generate_answer

context = """
A relational database stores data in tables.
The relational model was proposed by Edgar F. Codd in 1970.
"""

answer = generate_answer(
    "Who proposed the relational model?",
    context
)

print(answer)