
import sqlite3
from pathlib import Path
from datetime import datetime

from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

# ---------------------------------
# 1. SQLite Memory Database
# ---------------------------------

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "agent_memory.db"

conn = sqlite3.connect(str(DB_FILE))
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    information TEXT NOT NULL,
    created_at TEXT NOT NULL
)
""")
conn.commit()


# ---------------------------------
# 2. Save Memory Tool
# ---------------------------------

@tool
def save_memory(information: str) -> str:
    """Save useful user information in SQLite memory."""

    cursor.execute(
        "INSERT INTO memories (information, created_at) VALUES (?, ?)",
        (information, datetime.now().isoformat())
    )
    conn.commit()

    return "Information saved successfully."


# ---------------------------------
# 3. Search Memory Tool
# ---------------------------------

@tool
def search_memory(query: str) -> str:
    """Search previously saved user information."""

    cursor.execute(
        "SELECT information FROM memories WHERE information LIKE ?",
        (f"%{query}%",)
    )

    results = cursor.fetchall()

    if not results:
        return "No matching memory found."

    return "\n".join(row[0] for row in results)


# ---------------------------------
# 4. Calculator Tool
# ---------------------------------

@tool
def calculator(expression: str) -> str:
    """Calculate basic mathematical expressions."""

    try:
        allowed = set("0123456789+-*/(). ")

        if not all(char in allowed for char in expression):
            return "Invalid mathematical expression."

        return str(eval(expression, {"__builtins__": {}}, {}))

    except Exception:
        return "Calculation error."


# ---------------------------------
# 5. Connect to University RAG
# ---------------------------------

RAG_DIR = BASE_DIR.parent / "Lab-05-RAG"
DB_DIR = RAG_DIR / "chroma_db"

embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

vectorstore = Chroma(
    collection_name="university_documents",
    embedding_function=embeddings,
    persist_directory=str(DB_DIR)
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
)


@tool
def rag_search(question: str) -> str:
    """Search university documents and return relevant information."""

    docs = retriever.invoke(question)

    if not docs:
        return "No relevant information found in university documents."

    return "\n\n".join(
        doc.page_content for doc in docs
    )


# ---------------------------------
# 6. Initialize Ollama LLM
# ---------------------------------

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

tools = [
    calculator,
    save_memory,
    search_memory,
    rag_search
]

llm_with_tools = llm.bind_tools(tools)


# ---------------------------------
# 7. Agent Execution Loop
# ---------------------------------

print("RAG Powered AI Agent is ready!")
print("Available tools: Calculator, SQLite Memory, RAG Search")
print("Type 'exit' to stop.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Agent: Goodbye!")
        break

    if not user_input:
        continue

    messages = [
        SystemMessage(content="""
You are an intelligent University Assistant.

You have access to three main capabilities:

1. Calculator:
Use calculator for mathematical calculations.

2. SQLite Memory:
Use save_memory to remember useful information.
Use search_memory to retrieve previously saved information.

3. University RAG:
Use rag_search for questions about university documents.
Answer using the retrieved document information.
Do not invent university facts.

Always use the appropriate tool when required.
"""),
        HumanMessage(content=user_input)
    ]

    try:
        lower_input = user_input.lower()

        # Memory save
        if lower_input.startswith("remember that "):
            information = user_input[len("remember that "):]
            result = save_memory.invoke({
                "information": information
            })
            print("Agent:", result)

        # Memory search
        elif any(word in lower_input for word in [
            "remember", "favourite subject",
            "favorite subject", "what did i tell you"
        ]):
            query = "favourite subject"
            result = search_memory.invoke({
                "query": query
            })
            print("Agent:", result)

        # University RAG search
        elif any(word in lower_input for word in [
            "university", "uploaded document",
            "uploaded pdf", "document", "pdf"
        ]):
            result = rag_search.invoke({
                "question": user_input
            })
            print("Agent (RAG):", result)

        # Calculator and other questions
        else:
            response = llm_with_tools.invoke(messages)

            while response.tool_calls:
                messages.append(response)

                for tool_call in response.tool_calls:
                    selected_tool = next(
                        tool for tool in tools
                        if tool.name == tool_call["name"]
                    )

                    result = selected_tool.invoke(
                        tool_call["args"]
                    )

                    messages.append(
                        ToolMessage(
                            content=str(result),
                            tool_call_id=tool_call["id"]
                        )
                    )

                response = llm_with_tools.invoke(messages)

            print("Agent:", response.content)

    except Exception as error:
        print("Agent Error:", error)



# ---------------------------------
# 8. Close Database
# ---------------------------------

conn.close()
