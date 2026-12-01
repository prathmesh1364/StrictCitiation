# StrictCitation – AI-Powered Document Question Answering System

## 1. Project Overview

StrictCitation is an AI-powered Document Question Answering System built using Retrieval-Augmented Generation (RAG).

The main objective of this project is to allow users to upload PDF documents and ask questions based on their content. The system retrieves relevant information from the uploaded documents and generates answers using a locally running Large Language Model (LLM).

Unlike a traditional AI chatbot, StrictCitation focuses on providing document-grounded answers with verifiable citations, including source references and page numbers.

The system also supports understanding visual content such as images and pie charts extracted from PDF documents.

## 2. Key Features

- **PDF Document Processing:** Extracts text and images from PDF documents.
- **Text Chunking:** Divides extracted text into smaller, manageable chunks.
- **Embedding Generation:** Converts text into numerical vector representations.
- **Custom Vector Database:** Uses SQLite to store document information and embeddings instead of relying on ChromaDB.
- **Semantic Search:** Retrieves relevant document content based on the meaning of the user's question.
- **AI-Powered Answer Generation:** Generates answers using a locally running LLM.
- **Image Understanding:** Extracts and processes images from PDF documents to understand their visual content.
- **Pie Chart Understanding:** Processes chart-related visual information, including categories and values.
- **Citation Validation:** Validates generated citations against the retrieved document sources.
- **Local AI Processing:** Uses Ollama to run AI models locally.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Django | Web application framework |
| SQLite | Application database and custom vector storage |
| PyPDF | PDF text and image extraction |
| Ollama | Running local AI models |
| nomic-embed-text | Text embedding generation |
| llama3.2:3b | Answer generation |
| urllib | HTTP communication with Ollama API |
| Git & GitHub | Version control and source code management |

## 4. System Architecture

The system follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Processing Pipeline

1. User uploads a PDF document.
2. The system extracts text and images from the PDF.
3. Extracted text is divided into smaller chunks.
4. Images and chart-related content are processed for visual understanding.
5. Text chunks are converted into vector embeddings using the embedding model.
6. Embeddings and related metadata are stored in the custom SQLite-based vector storage.

### Question Answering Pipeline

1. User submits a question.
2. The question is converted into an embedding.
3. The retrieval system searches for semantically relevant document chunks.
4. Relevant context is passed to the LLM.
5. Ollama runs the llama3.2:3b model to generate an answer.
6. The citation validator checks the generated source references.
7. The final answer is presented with supporting citations and page references.

## 5. AI Models

### nomic-embed-text

Used to convert document text and user questions into numerical embeddings for semantic similarity search.

### llama3.2:3b

Used as the language model to generate answers based on the retrieved document context.

### Ollama

Provides a local environment to run the AI models without depending on a cloud-based LLM API.

## 6. Database Design

The project uses SQLite for two different purposes:

- **db.sqlite3:** Stores Django application-related database information.
- **vector_store.db:** Stores vector-related document data and embeddings.

A custom vector storage and retrieval mechanism is used instead of ChromaDB.

## 7. Image and Chart Understanding

StrictCitation also works with visual information inside PDF documents.

The system extracts embedded images and processes their content to generate descriptions. This functionality is intended to make document information available beyond plain text.

Pie charts and other visual elements can provide additional context, such as categories, percentages, and data relationships.

## 8. Citation and Validation

Citation validation is an important part of StrictCitation.

The system checks generated citations against the available retrieved document sources. Its objective is to reduce unsupported answers and improve the traceability of AI-generated responses.

## 9. Project Structure

```text
StrictCitiation/
│
├── assistant/
├── config/
├── rag_engine/
├── media/
├── templates/
│   └── assistant/
│
├── manage.py
├── db.sqlite3
├── vector_store.db
├── eval.py
├── debug_retriever.py
├── test_embeddings.py
├── test_generator.py
├── test_image_understanding.py
├── test_ingestion.py
├── test_pdf_images.py
├── test_retriever.py
└── test_vector_store.py
```

## 10. Project Objective

The goal of StrictCitation is to build a reliable document-based AI assistant that can understand text and visual information from PDF documents, retrieve relevant content, and generate answers supported by verifiable document references.

The project focuses on improving answer reliability, source traceability, and reducing hallucinations through Retrieval-Augmented Generation and citation validation.

---

**Project Name:** StrictCitation

**Architecture:** Retrieval-Augmented Generation (RAG)

**AI Execution:** Local LLM using Ollama

**Database:** SQLite with custom vector storage