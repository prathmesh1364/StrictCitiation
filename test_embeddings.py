
from rag_engine.embeddings import generate_embeddings

texts = [
    "Hospital must maintain patient records.",
    "Doctors should follow medical regulations."
]

embeddings = generate_embeddings(texts)

print("Number of embeddings:", len(embeddings))
print("Vector dimensions:", len(embeddings[0]))
print("First 10 values:", embeddings[0][:10])
