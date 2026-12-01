
from rag_engine.image_understanding import describe_image

image_path = "page_1_image_1_Im0.jpg"

print("Analyzing image:", image_path)

description = describe_image(image_path)

print("\nIMAGE DESCRIPTION:")
print(description)
