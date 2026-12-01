
from pathlib import Path
from rag_engine.ingestion import process_document

# Folder containing uploaded documents
documents_folder = Path("media/documents")

# Get all supported files
supported_extensions = [".pdf", ".txt", ".md"]

files = [
    file for file in documents_folder.iterdir()
    if file.is_file() and file.suffix.lower() in supported_extensions
]

if not files:
    print("No documents found!")
else:
    for file_path in files:
        print("\nProcessing:", file_path.name)

        chunks = process_document(file_path)

        print("Total chunks:", len(chunks))

        for index, chunk in enumerate(chunks, start=1):
            print("\nChunk:", index)
            print("Source:", chunk["source"])
            print("Page:", chunk["page"])
            print("Text:", chunk["text"][:150])
            print("-" * 50)

print("\nAll documents processed!")
