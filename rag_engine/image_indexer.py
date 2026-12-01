
from pathlib import Path

from pypdf import PdfReader

from rag_engine.image_understanding import describe_image
from rag_engine.embeddings import generate_embeddings
from rag_engine.vector_store import store_image_chunks


BASE_DIR = Path(__file__).resolve().parent.parent

IMAGE_DIR = BASE_DIR / "media" / "extracted_images"


def index_pdf_images(pdf_path):

    pdf_path = Path(pdf_path)

    reader = PdfReader(pdf_path)

    document_image_dir = IMAGE_DIR / pdf_path.stem
    document_image_dir.mkdir(parents=True, exist_ok=True)

    image_chunks = []

    for page_number, page in enumerate(reader.pages, start=1):

        images = list(page.images)

        for image_number, image in enumerate(images, start=1):

            print(
                f"Analyzing page {page_number}, "
                f"image {image_number}"
            )

            extension = Path(image.name).suffix or ".png"

            image_path = (
                document_image_dir /
                f"page_{page_number}_image_{image_number}{extension}"
            )

            # Save extracted image
            image_path.write_bytes(image.data)

            try:
                # Ask Qwen to understand the image
                description = describe_image(image_path)

                if not description.strip():
                    print("Empty description. Skipping.")
                    continue

                image_chunks.append({
                    "text": description,
                    "source": pdf_path.name,
                    "page": page_number,
                    "section": f"Image: {image_path.name}"
                })

                print("Image description generated.")

            except Exception as error:
                print("Image processing failed:", error)

    if not image_chunks:
        print("No image descriptions generated.")
        return

    # Generate embeddings for descriptions
    texts = [
        chunk["text"] for chunk in image_chunks
    ]

    embeddings = generate_embeddings(texts)

    # Store without deleting normal text chunks
    store_image_chunks(image_chunks, embeddings)

    print("\nImage indexing completed!")
    print("Images indexed:", len(image_chunks))


if __name__ == "__main__":

    pdf_path = BASE_DIR / "media" / "documents" / "nist.ai.100-1.pdf"

    index_pdf_images(pdf_path)
