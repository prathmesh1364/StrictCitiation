# StrictCitation – Knowledge Assistant

## 1. Project Overview

**StrictCitation** is an AI-powered Knowledge Assistant that uses Retrieval-Augmented Generation (RAG) to answer questions from uploaded documents.

The system allows users to upload PDF, Markdown (`.md`), and text (`.txt`) documents and ask questions about their content.

Unlike a general AI chatbot, StrictCitation generates answers using only the information available in the uploaded documents. Every factual answer must include a citation containing the original document filename and page number.

If the required information is not available in the documents, the system responds:

`I cannot answer this based on the provided documents.`

The main objective of this project is to reduce AI hallucinations and provide reliable, document-based answers with source references.

---

## 2. Project Objectives

- Build a document-based Question Answering system.
- Implement Retrieval-Augmented Generation (RAG).
- Extract information from PDF, Markdown, and text files.
- Generate embeddings using a local embedding model.
- Store document chunks and embeddings in SQLite.
- Retrieve relevant information based on user questions.
- Generate answers using a locally running Large Language Model.
- Provide citations for factual statements.
- Prevent unsupported answers and invalid citations.
- Support image understanding from PDF documents.

---

## 3. Key Features

### Document Processing
- Supports PDF, Markdown, and TXT documents.
- Extracts text from uploaded documents.
- Splits extracted text into smaller chunks.
- Maintains document filename and page information.

### Embedding Generation
- Uses the `nomic-embed-text` model.
- Converts document chunks into numerical vectors.
- Generates embeddings for user questions.

### Vector Storage
- Uses SQLite as a local database.
- Stores document chunks, metadata, and embeddings.
- Supports retrieval using cosine similarity.

### Semantic Search
- Searches document chunks based on question meaning.
- Retrieves the most relevant chunks.
- Supports text-based and image-description-based retrieval.

### AI Answer Generation
- Uses the `llama3.2:3b` model through Ollama.
- Generates answers using retrieved document context.
- Uses a strict prompt to prevent unsupported answers.

### Citation Validation
- Checks whether citations exist in the retrieved document chunks.
- Rejects answers containing invalid or missing citations.
- Returns the predefined refusal message when validation fails.

### Image Understanding
- Extracts embedded images from PDF documents.
- Uses the `qwen2.5vl:3b` vision model to understand images.
- Generates textual descriptions of image content.
- Stores image descriptions for semantic retrieval.
- Maintains the original PDF filename and page number.

### Web Interface
- Built using Django.
- Allows users to interact with the Knowledge Assistant.
- Displays answers and source information.

---

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django | Web application framework |
| SQLite | Local database and vector storage |
| Ollama | Runs AI models locally |
| nomic-embed-text | Generates text embeddings |
| llama3.2:3b | Generates answers |
| qwen2.5vl:3b | Understands PDF images |
| pypdf | Extracts text and images from PDFs |
| Pillow | Image preprocessing |
| NumPy | Numerical operations and cosine similarity |
| HTML | Frontend structure |
| CSS | Frontend styling |
| Git and GitHub | Version control and project hosting |

---

## 5. System Architecture

The project follows a modular RAG architecture.

```text
                  USER
                    |
                    v
              DJANGO WEB UI
                    |
                    v
              USER QUESTION
                    |
                    v
             QUESTION EMBEDDING
                    |
                    v
              OLLAMA MODEL
             nomic-embed-text
                    |
                    v
             SQLITE DATABASE
                    |
                    v
             SEMANTIC RETRIEVAL
                    |
                    v
              TOP-K CHUNKS
                    |
                    v
              PROMPT BUILDER
                    |
                    v
              OLLAMA GENERATOR
                llama3.2:3b
                    |
                    v
             CITATION VALIDATOR
                    |
              +-----+-----+
              |           |
           VALID       INVALID
              |           |
              v           v
          FINAL ANSWER  REFUSAL
              |
              v
          DJANGO WEB UI
```

### Document Ingestion Flow

```text
        DOCUMENT UPLOAD
               |
               v
        DOCUMENT EXTRACTION
               |
          +----+----+
          |         |
          v         v
       PDF/TXT     IMAGES
          |         |
          v         v
       TEXT       QWEN VISION
       CHUNKS        |
          |          v
          |     IMAGE DESCRIPTION
          |          |
          +----+-----+
               |
               v
        EMBEDDING GENERATION
               |
               v
          SQLITE STORAGE
```

---

## 6. Project Structure

```text
StrictCitation/
│
├── assistant/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── rag_engine/
│   ├── ingestion.py
│   ├── indexer.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── prompt.py
│   ├── generator.py
│   ├── validator.py
│   ├── image_understanding.py
│   └── image_indexer.py
│
├── templates/
│   └── assistant/
│       └── home.html
│
├── media/
│   ├── documents/
│   └── extracted_images/
│
├── logs/
│
├── documents/
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 7. How the Project Works

### Step 1: Document Upload

Users upload documents through the Django application or Django Admin.

Supported formats:
- PDF
- TXT
- Markdown

### Step 2: Text Extraction

The ingestion module extracts text from documents.

- `pypdf` extracts PDF text.
- Python file handling reads TXT and Markdown files.
- Page numbers and source filenames are maintained.

### Step 3: Text Chunking

Large documents are divided into smaller chunks.

Current configuration:

- Chunk size: 1000 characters
- Chunk overlap: 150 characters

Chunking helps the retrieval system find relevant information without processing an entire document at once.

### Step 4: Embedding Generation

The `nomic-embed-text` model converts document chunks into numerical vectors.

The same model generates embeddings for user questions.

The model produces 768-dimensional embeddings.

### Step 5: SQLite Storage

Document chunks, embeddings, filenames, page numbers, and section information are stored in SQLite.

The vector store supports storing and retrieving both document text and image descriptions.

### Step 6: Semantic Retrieval

When a user asks a question:

1. The question is converted into an embedding.
2. The system compares it with stored document embeddings.
3. Cosine similarity is used to calculate relevance.
4. The most relevant chunks are selected.

### Step 7: Prompt Construction

The prompt module combines:

- System instructions
- User question
- Retrieved document chunks
- Source filenames
- Page numbers
- Valid citation formats

The prompt instructs the model to answer only from the supplied context.

### Step 8: Answer Generation

The `llama3.2:3b` model generates an answer using the retrieved context.

The model runs locally through Ollama.

### Step 9: Citation Validation

The validator checks citations against the retrieved chunks.

If citations are missing or invalid, the system rejects the answer and returns the predefined refusal message.

### Step 10: Display Answer

The Django application displays the generated answer and source information to the user.

---

## 8. AI Models Used

### 1. nomic-embed-text

**Purpose:** Embedding generation.

It converts text into numerical vectors so the system can understand semantic similarity between questions and document content.

- Model: `nomic-embed-text`
- Embedding dimensions: 768
- Used for document embeddings and question embeddings.

### 2. llama3.2:3b

**Purpose:** Answer generation.

It receives the retrieved document chunks and user question and generates a response based on the supplied context.

- Model: `llama3.2:3b`
- Used through
