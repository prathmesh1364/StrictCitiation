
from rag_engine.retriever import retrieve_documents

question = "What are the key principles of AI risk management?"

results = retrieve_documents(question, top_k=3)

print("\nQUESTION:", question)

for index, result in enumerate(results, start=1):

    print("\n", "=" * 60)
    print("RESULT:", index)
    print("SOURCE:", result["source"])
    print("PAGE:", result["page"])
    print("SCORE:", round(result["score"], 4))
    print("\nFULL RETRIEVED TEXT:")
    print(result["text"])
