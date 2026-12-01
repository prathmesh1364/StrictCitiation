from rag_engine.vector_store import create_table, get_all_chunks, DB_PATH

create_table()

print("SQLite database created successfully!")
print("Database location:", DB_PATH)

chunks = get_all_chunks()
print("Existing stored chunks:", len(chunks))