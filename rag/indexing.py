from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_qdrant import  QdrantVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
pdf_path = Path(__file__).parent / "resume.pdf"

# Load the PDF document
loader = PyPDFLoader(str(pdf_path))
pages = loader.load()

# Split the document into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100,  
)

chunks = text_splitter.split_documents(pages)

# create vector embeddings for each chunk
MODEL = "nomic-embed-text"
base_url = "http://localhost:11434"
embeddings = OllamaEmbeddings(
    model=MODEL,
    base_url=base_url,
)

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embeddings,
    url="http://localhost:6333",
    collection_name="resume",
)

print(f"Indexed {len(chunks)} chunks into Qdrant collection 'resume'.")