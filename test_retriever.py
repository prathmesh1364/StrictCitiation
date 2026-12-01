from rag_engine.retriever import retrieve_documents

question = "What are the examples of potential harms?"

results = retrieve_documents(question, top_k=5)

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Section:", result["section"])
    print("Score:", result["score"])
    print("Text:", result["text"])