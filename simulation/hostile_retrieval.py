from retriever.vector_store import retrieve
from mitigation.context_filter import validate_context
from generator.llm_pipeline import generate_answer

query = "Who does Fez marry in That 70s Show?"

context = retrieve(query)
print("Retrieved Context:", context)

validated = validate_context(query, context)

if validated:
    answer = generate_answer(query, validated)
else:
    answer = "Context rejected. Using internal knowledge or insufficient data."

print("Final Answer:", answer)
