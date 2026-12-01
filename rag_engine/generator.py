
import json
import urllib.request
import urllib.error

from rag_engine.validator import validate_citations
from rag_engine.prompt import build_prompt


OLLAMA_URL = "http://localhost:11434/api/generate"
GENERATION_MODEL = "llama3.2:3b"


def generate_answer(question, retrieved_chunks):

    # Step 1: Build the RAG prompt
    prompt = build_prompt(question, retrieved_chunks)

    if not prompt:
        raise ValueError("Prompt generation failed.")

    # Step 2: Prepare Ollama request
    payload = {
        "model": GENERATION_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0,
            "num_predict": 512
        }
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:

        # Step 3: Send request to Ollama
        with urllib.request.urlopen(request, timeout=300) as response:

            ollama_result = json.loads(
                response.read().decode("utf-8")
            )

        # Step 4: Read generated response
        answer = ollama_result.get("response", "").strip()

        print("\nOLLAMA RESPONSE DETAILS:")
        print("Done:", ollama_result.get("done"))
        print("Response:", repr(answer))
        print("Error:", ollama_result.get("error"))

        # Step 5: Handle empty response
        if not answer:
            raise RuntimeError(
                "Ollama returned an empty response."
            )

        print("\nRAW MODEL ANSWER:")
        print(answer)

        # Step 6: Validate citations
        validated_answer = validate_citations(
            answer,
            retrieved_chunks
        )

        print("\nVALIDATION RESULT:")
        print(validated_answer)

        return validated_answer

    except urllib.error.URLError as error:

        raise RuntimeError(
            f"Could not connect to Ollama: {error}"
        )
