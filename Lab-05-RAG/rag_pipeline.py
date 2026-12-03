
from pathlib import Path

from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "chroma_db"

# Load embedding model
embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

# Connect to existing ChromaDB
vectorstore = Chroma(
    collection_name="university_documents",
    embedding_function=embeddings,
    persist_directory=str(DB_DIR)
)

# Create retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
)

# Load LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Prompt template
prompt = ChatPromptTemplate.from_template("""
You are a helpful university learning assistant.

Answer the question using ONLY the context below.
If the answer is not in the context, say:
"I could not find this information in the uploaded document."

Context:
{context}

Question:
{question}

Answer:
""")

print("University RAG Assistant is ready!")
print("Ask questions about your uploaded PDF.")
print("Type 'exit' to stop.\n")

while True:
    question = input("You: ").strip()

    if question.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    if not question:
        continue

    # Retrieve relevant document chunks
    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    # Generate answer
    messages = prompt.format_messages(
        context=context,
        question=question
    )

    response = llm.invoke(messages)

    print("\nAssistant:", response.content)
    print("\n" + "-" * 50 + "\n")
