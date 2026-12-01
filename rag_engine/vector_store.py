
import sqlite3
import json
from pathlib import Path

# Database file location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "vector_store.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS document_chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                source TEXT NOT NULL,
                page INTEGER,
                section TEXT,
                embedding TEXT NOT NULL
            )
        """)


def store_chunks(chunks, embeddings):

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match")

    create_table()

    with get_connection() as connection:

        # Remove older chunks for these sources before storing updated ones
        sources = list({chunk["source"] for chunk in chunks})

        for source in sources:
            connection.execute(
                "DELETE FROM document_chunks WHERE source = ?",
                (source,)
            )

        connection.executemany("""
            INSERT INTO document_chunks
            (text, source, page, section, embedding)
            VALUES (?, ?, ?, ?, ?)
        """, [
            (
                chunk["text"],
                chunk["source"],
                chunk["page"],
                chunk["section"],
                json.dumps(embedding)
            )
            for chunk, embedding in zip(chunks, embeddings)
        ])


def get_all_chunks():

    create_table()

    with get_connection() as connection:
        cursor = connection.execute("""
            SELECT id, text, source, page, section, embedding
            FROM document_chunks
        """)

        rows = cursor.fetchall()

    results = []

    for row in rows:
        results.append({
            "id": row[0],
            "text": row[1],
            "source": row[2],
            "page": row[3],
            "section": row[4],
            "embedding": json.loads(row[5])
        })

    return results


def store_image_chunks(chunks, embeddings):

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match")

    with get_connection() as connection:

        # Delete only previously indexed image descriptions
        # Do not delete normal PDF text chunks
        for source in {chunk["source"] for chunk in chunks}:
            connection.execute("""
                DELETE FROM document_chunks
                WHERE source = ?
                AND section LIKE 'Image:%'
            """, (source,))

        connection.executemany("""
            INSERT INTO document_chunks
            (text, source, page, section, embedding)
            VALUES (?, ?, ?, ?, ?)
        """, [
            (
                chunk["text"],
                chunk["source"],
                chunk["page"],
                chunk["section"],
                json.dumps(embedding)
            )
            for chunk, embedding in zip(chunks, embeddings)
        ])
