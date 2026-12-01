
from pathlib import Path

from rag_engine.ingestion import process_document
from rag_engine.embeddings import generate_embeddings
from rag_engine.vector_store import store_chunks


BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = BASE_DIR / "media" / "documents"

SUPPORTED_EXTENSIONS = [".pdf", ".txt", ".md"]


def index_documents():

    files = [
        file for file in DOCUMENTS_DIR.iterdir()
        if file.is_file()
        and file.suffix.lower() in SUPPORTED_EXTENSIONS
    ]

    if not files:
        print("No documents found!")
        return

    total_chunks = 0

    for file_path in files:

        print(f"\nProcessing: {file_path.name}")

        try:
            # 1. Extract text and create chunks
            chunks = process_document(file_path)

            if not chunks:
                print("No text found in this document.")
                continue

            print("Total chunks:", len(chunks))

            # 2. Generate embeddings in batches
            all_embeddings = []

            batch_size = 32

            for start in range(0, len(chunks), batch_size):

                batch = chunks[start:start + batch_size]

                texts = [chunk["text"] for chunk in batch]

                embeddings = generate_embeddings(texts)

                all_embeddings.extend(embeddings)

                print(
                    f"Generated embeddings: "
                    f"{len(all_embeddings)}/{len(chunks)}"
                )

            # 3. Store chunks and embeddings in SQLite
            store_chunks(chunks, all_embeddings)

            total_chunks += len(chunks)

            print("Successfully stored:", file_path.name)

        except Exception as error:
            print("Error processing:", file_path.name)
            print("Reason:", error)

    print("\nDocument indexing completed!")
    print("Total chunks indexed:", total_chunks)


if __name__ == "__main__":
    index_documents()
