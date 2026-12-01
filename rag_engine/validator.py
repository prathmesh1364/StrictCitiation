
import re

REFUSAL = "I cannot answer this based on the provided documents."

def validate_citations(answer, retrieved_chunks):

    if REFUSAL in answer:
        return REFUSAL

    # Build the list of valid source and page combinations
    valid_sources = {
        (chunk["source"], chunk["page"])
        for chunk in retrieved_chunks
        if chunk["page"] is not None
    }

    # Find citations in the generated answer
    citations = re.findall(
        r"\[([^,\]]+),\s*Page\s+(\d+)\]",
        answer
    )

    if not citations:
        return REFUSAL

    # Check whether every citation exists in retrieved chunks
    for source, page in citations:

        citation = (source.strip(), int(page))

        if citation not in valid_sources:
            return REFUSAL

    return answer
