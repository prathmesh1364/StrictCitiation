
from pathlib import Path
from pypdf import PdfReader


def extract_pdf(file_path):
    """Extract text from each PDF page."""
    reader = PdfReader(file_path)
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append({
                "text": text,
                "page": page_number,
                "section": None
            })

    return documents


def extract_text(file_path):
    """Extract text from TXT and Markdown files."""
    text = Path(file_path).read_text(encoding="utf-8")

    return [{
        "text": text,
        "page": None,
        "section": None
    }]


def extract_document(file_path):
    """Choose the correct extractor based on file extension."""
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return extract_pdf(file_path)

    elif extension in [".txt", ".md"]:
        return extract_text(file_path)

    else:
        raise ValueError("Unsupported file format")


def chunk_text(text, chunk_size=1000, overlap=150):
    """Split text into overlapping chunks."""
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def process_document(file_path):
    """Extract and chunk a document while preserving citations."""
    extracted_pages = extract_document(file_path)
    final_chunks = []

    for page_data in extracted_pages:
        chunks = chunk_text(page_data["text"])

        for chunk in chunks:
            final_chunks.append({
                "text": chunk,
                "source": Path(file_path).name,
                "page": page_data["page"],
                "section": page_data["section"]
            })

    return final_chunks
