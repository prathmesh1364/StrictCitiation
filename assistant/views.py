from django.shortcuts import render

# Create your views here.

import time

from django.shortcuts import render

from rag_engine.retriever import retrieve_documents
from rag_engine.generator import generate_answer


def home(request):

    answer = None
    question = ""
    error = None
    citations = []
    latency = None

    if request.method == "POST":

        question = request.POST.get("question", "").strip()

        if not question:
            error = "Please enter a question."

        else:
            try:
                start_time = time.time()

                # Step 1: Retrieve relevant document chunks
                retrieved_chunks = retrieve_documents(
                    question,
                    top_k=5
                )

                # Step 2: Generate answer
                if retrieved_chunks:
                    answer = generate_answer(
                        question,
                        retrieved_chunks
                    )
                else:
                    answer = (
                        "I cannot answer this based on "
                        "the provided documents."
                    )

                # Step 3: Prepare citation information
                if answer != (
                    "I cannot answer this based on the provided documents."
                ):
                    citations = [
                        {
                            "source": chunk["source"],
                            "page": chunk["page"]
                        }
                        for chunk in retrieved_chunks
                        if chunk["page"] is not None
                    ]

                    # Remove duplicate citations
                    citations = list({
                        (item["source"], item["page"]): item
                        for item in citations
                    }.values())

                latency = round(time.time() - start_time, 2)

            except Exception as exception:
                error = f"Something went wrong: {exception}"

    return render(
        request,
        "assistant/home.html",
        {
            "question": question,
            "answer": answer,
            "citations": citations,
            "error": error,
            "latency": latency,
        }
    )
