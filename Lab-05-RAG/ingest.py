
from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

# Project folders
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "chroma_db"

# Read PDF documents
documents = []

for pdf_file in DATA_DIR.glob("*.pdf"):
    print(f"Reading PDF: {pdf_file.name}")
    loader = PyMuPDFLoader(str(pdf_file))
    documents.extend(loader.load())

if not documents:
    raise SystemExit("No PDF files found in data folder!")

# Split PDF text into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

print(f"Total chunks created: {len(chunks)}")

# Create embeddings using Ollama
embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

# Save documents in ChromaDB
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=str(DB_DIR),
    collection_name="university_documents"
)

print("PDF ingestion completed successfully!")
print("Documents saved in ChromaDB.")
