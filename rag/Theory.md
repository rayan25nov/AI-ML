# Retrieval-Augmented Generation (RAG) Theory

Retrieval-Augmented Generation (RAG) is a technique used to give Large Language Models (LLMs) access to specific, private, or up-to-date data that was not part of their initial training set.

---

## 1. The Problem Statement

The primary challenge with standard LLMs is that they have a "knowledge cutoff" and do not have access to your private data or internal documents.

![Problem Statement](images/1_problem_statement.png)

When a user asks a specific question like *"Can you tell me about case number 32"*, a base LLM will likely fail or hallucinate because it **does not have context about YOUR DATA**.

---

## 2. Naive RAG (Context Injection)

One way to solve this is by stuffing all your data into the system prompt.

![Naive RAG](images/2_naive_based_rag.png)

### The Limitations:
1. **Cost**: Sending thousands or millions of tokens in every request is extremely expensive.
2. **Context Window Limited**: Even with models supporting 1M+ tokens, you cannot fit everything (e.g., 500,000 documents) efficiently.
3. **Performance**: LLMs can "get lost in the middle" of very long contexts.

---

## 3. The RAG Pipeline: Indexing Phase

To handle large datasets efficiently, we first process the data into a searchable format.

![Indexing Phase](images/3_rag_pipeline_indexing.png)

### Steps:
1. **Raw Data**: Loading your documents.
2. **Chunking**: Breaking down large documents into smaller, manageable pieces (chunks).
3. **Embedding Model**: Converting text chunks into numerical vectors (mathematical representations of meaning).
4. **Vector Database**: Storing these vectors along with metadata (like `{ page_num, doc }`) for fast similarity searching.

---

## 4. The RAG Pipeline: Retrieval Phase

When a user asks a question, we only "retrieve" the most relevant pieces of information.

![Retrieval Phase](images/4_retrival.png)

### How it works:
1. **Query Embedding**: The user's query is converted into a vector using the same embedding model.
2. **Vector Search**: We search the Vector DB for chunks that are mathematically similar to the query vector.
3. **Context Injection**: We get "only and only the relevant chunks" and pass them to the LLM (e.g., GPT-5).
4. **Augmented Response**: The LLM uses this specific context to provide an accurate, grounded answer.

---

## 5. Overall Architecture

The complete RAG system entails tuning many different parameters, components, and models to work in harmony.

![Overall Architecture](images/5_overall_architecture.png)

### Summary of Workflow:
- **Data Preparation**: Raw Data -> Information Extraction (OCR, PDF extraction) -> Chunking -> Embedding -> Vector Database.
- **RAG Loop**: User Query -> Embedding -> Vector Search -> Relevant Data Retrieval -> LLM Generation -> Final Response.

---
*Generated for learning and reference purposes.*
