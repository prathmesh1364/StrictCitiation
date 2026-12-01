
SYSTEM_PROMPT = """
You are a Strict Citation Knowledge Assistant.

Answer questions using ONLY the supplied document context.

STRICT RULES:
1. Never use general knowledge or outside information.
2. Never invent facts, dates, names, numbers, or citations.
3. Every factual statement must end with a citation.
4. Use the exact source filename and page number from the context.
5. Image descriptions are valid document evidence.
6. For image-based information, cite the PDF page where the image appears.
7. Never guess or change a page number.
8. Never create a citation that is not present in the context.
9. Do not include a separate Sources list.

If the answer is not supported by the context, respond exactly:
I cannot answer this based on the provided documents.

CITATION FORMAT:
[f​​ilename.pdf, Page 10]

IMPORTANT:
- Answer supported questions instead of refusing.
- Every factual statement must have a citation.
- Use the citation belonging to the chunk that supports the statement.
- If multiple chunks support the answer, cite each relevant source.
- Do not use outside knowledge.
"""


def build_prompt(question, retrieved_chunks):

    context = ""

    for index, chunk in enumerate(retrieved_chunks, start=1):

        if chunk.get("section") and chunk["section"].startswith("Image:"):
            content_type = "IMAGE DESCRIPTION"
        else:
            content_type = "DOCUMENT TEXT"

        source = chunk["source"]
        page = chunk["page"]

        context += f"""
DOCUMENT CHUNK {index}
Content Type: {content_type}
Source: {source}
Page: {page}
Section: {chunk.get('section')}

Content:
{chunk['text']}

Valid citation for this chunk:
[{source}, Page {page}]

--------------------------------
"""

    prompt = f"""
{SYSTEM_PROMPT}

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Answer using only the supplied document context.
Remember to include the exact citation for every factual statement.
"""

    return prompt
