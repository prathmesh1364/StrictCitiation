
from pypdf import PdfReader
from pathlib import Path

pdf_path = Path("media/documents/nist.ai.100-1.pdf")

reader = PdfReader(pdf_path)

print("Total pages:", len(reader.pages))

for page_number, page in enumerate(reader.pages, start=1):

    images = list(page.images)

    if images:
        print(
            f"Page {page_number}: "
            f"{len(images)} images found"
        )

        for index, image in enumerate(images, start=1):

            output_path = (
                f"page_{page_number}_image_{index}_{image.name}"
            )

            with open(output_path, "wb") as file:
                file.write(image.data)

            print("Saved:", output_path)

print("Image extraction completed!")
