

from langchain_community.embeddings import OllamaEmbeddings
from openai import OpenAI
from langchain_qdrant import QdrantVectorStore


MODEL = "nomic-embed-text"
base_url = "http://localhost:11434"
embeddings = OllamaEmbeddings(
    model=MODEL,
    base_url=base_url,
)

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embeddings,
    url="http://localhost:6333",
    collection_name="resume",
)

# take user input query and perform a similarity search in the vector database

user_query = input("Enter your query: ")

def search_resume(query: str, top_k: int = 3):
    results = vector_db.similarity_search(query, k=top_k)
    return results

context = search_resume(user_query)
SYSTEM_PROMPT = f"""
    You are a helpful AI assistant. Answer questions based on the provided resume content.
    If the answer is not found in the resume, respond with 'I don't know'.
    
    Context: {context}
"""

client = OpenAI(base_url = "http://localhost:11434/v1", api_key = "ollama")

MODEL = "gemma4:e2b"

response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_query},
        ],
)

print("Assistant:", response.choices[0].message.content)


