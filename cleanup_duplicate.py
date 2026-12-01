
import sqlite3

from rag_engine.vector_store import DB_PATH

connection = sqlite3.connect(DB_PATH)

connection.execute("""
    DELETE FROM document_chunks
    WHERE source = ?
""", ("nist_5JH0tms.ai.100-1.pdf",))

connection.commit()
connection.close()

print("Duplicate NIST records removed successfully!")
