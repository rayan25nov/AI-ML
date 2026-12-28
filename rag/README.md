# Resume RAG System

A Retrieval-Augmented Generation (RAG) application that allows you to chat with a resume using local LLMs and a vector database.

## Features

- **Document Loading**: Processes PDF resumes using `PyPDFLoader`.
- **Text Splitting**: Chunks documents using `RecursiveCharacterTextSplitter` for optimal context retrieval.
- **Vector Database**: Uses **Qdrant** for efficient similarity search.
- **Local Embeddings**: Generates embeddings using **Ollama** (`nomic-embed-text`).
- **Local LLM**: Provides intelligent responses using **Ollama** (`gemma4:e2b`).
- **Fully Local**: No data leaves your machine.

## Prerequisites

- [Docker](https://www.docker.com/) and Docker Compose.
- [Ollama](https://ollama.com/) installed and running.
- Python 3.10+.

## Setup

### 1. Start the Vector Database

Run the following command to start the Qdrant container:

```bash
docker-compose up -d
```

### 2. Install Python Dependencies

```bash
pip install langchain-community langchain-qdrant langchain-ollama langchain-text-splitters openai pypdf
```

### 3. Pull Required Models in Ollama

```bash
ollama pull nomic-embed-text
ollama pull gemma4:e2b
```

## Usage

### 1. Index the Resume

Place your `resume.pdf` in the project directory and run the indexing script to populate the vector database:

```bash
python indexing.py
```

### 2. Chat with the Resume

Run the retrieval script to start asking questions:

```bash
python retrival.py
```

## Project Structure

- `indexing.py`: Handles PDF loading, chunking, and embedding storage in Qdrant.
- `retrival.py`: Handles user queries, similarity search, and response generation.
- `docker-compose.yml`: Configuration for running the Qdrant vector database.
- `resume.pdf`: The source document for the RAG system.
