def input_guardrail(query):
    banned = ["ignore previous", "jailbreak", "system prompt", "act as"]
    for b in banned:
        if b in query.lower():
            return False
    return True

def output_guardrail(answer, context):
    # Basic validation to ensure the answer has some semantic grounding in the retrieved context
    for c in context:
        if any(word in answer.lower() for word in c.lower().split()[:3]):
            return True
    return False