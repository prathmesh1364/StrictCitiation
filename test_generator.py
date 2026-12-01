from rag_engine.retriever import retrieve_documents
from rag_engine.prompt import build_prompt

question = "What are the examples of potential harms?"

results = retrieve_documents(question, top_k=5)

prompt = build_prompt(question, results)

print("Retrieved chunks:", len(results))
print("Prompt characters:", len(prompt))
print("\nPROMPT:")
print(prompt)