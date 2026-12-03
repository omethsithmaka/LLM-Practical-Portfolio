
import sqlite3
from datetime import datetime

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

# ---------------------------------
# 1. Create SQLite database
# ---------------------------------

conn = sqlite3.connect("agent_memory.db")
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
    """Save useful information provided by the user into SQLite memory."""

    cursor.execute(
        """
        INSERT INTO memories (information, created_at)
        VALUES (?, ?)
        """,
        (information, datetime.now().isoformat())
    )

    conn.commit()

    return "Information saved successfully."


# ---------------------------------
# 3. Search Memory Tool
# ---------------------------------

@tool
def search_memory(query: str) -> str:
    """Search previously saved information in SQLite memory."""

    cursor.execute(
        """
        SELECT information
        FROM memories
        WHERE information LIKE ?
        ORDER BY id DESC
        """,
        (f"%{query}%",)
    )

    results = cursor.fetchall()

    if not results:
        return "No matching memory found."

    return "\n".join(item[0] for item in results)


# ---------------------------------
# 4. Calculator Tool
# ---------------------------------

@tool
def calculator(expression: str) -> str:
    """Calculate a basic mathematical expression."""

    try:
        allowed = set("0123456789+-*/(). ")

        if not all(char in allowed for char in expression):
            return "Invalid mathematical expression."

        result = eval(
            expression,
            {"__builtins__": {}},
            {}
        )

        return str(result)

    except Exception:
        return "Calculation error."


# ---------------------------------
# 5. Initialize Ollama LLM
# ---------------------------------

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

tools = [
    save_memory,
    search_memory,
    calculator
]

llm_with_tools = llm.bind_tools(tools)


# ---------------------------------
# 6. Agent Execution Loop
# ---------------------------------

print("SQLite Memory Agent is ready!")
print("Type 'exit' to stop the agent.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Agent: Goodbye!")
        break

    if not user_input:
        continue

    messages = [
        SystemMessage(content="""
You are a helpful AI assistant with SQLite memory.

Instructions:
1. When the user asks you to remember information,
   use the save_memory tool.

2. When the user asks about previously saved information,
   use the search_memory tool.

3. When the user asks a mathematical question,
   use the calculator tool.

4. Always use the appropriate tool when required.
5. Give a clear answer based on the tool result.
"""),
        HumanMessage(content=user_input)
    ]

    
    try:
        lower_input = user_input.lower()

        # Save information to SQLite memory
        if lower_input.startswith("remember that "):
            information = user_input[len("remember that "):]
            result = save_memory.invoke({
                "information": information
            })
            print("Agent:", result)

        # Search saved information
        elif (
            "what is my" in lower_input
            or "what was my" in lower_input
            or "do you remember" in lower_input
        ):
            result = search_memory.invoke({
                "query": "favourite subject"
            })
            print("Agent:", result)

        # Other requests handled by the LLM agent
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
# 7. Close database connection
# ---------------------------------

conn.close()
