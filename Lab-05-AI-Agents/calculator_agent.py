
import ast
import operator
import subprocess
import time
import pyautogui

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

# Initialize Ollama LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Safe mathematical operations
operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg
}

def safe_calculate(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in operators:
        return operators[type(node.op)](
            safe_calculate(node.left),
            safe_calculate(node.right)
        )
    if isinstance(node, ast.UnaryOp) and type(node.op) in operators:
        return operators[type(node.op)](safe_calculate(node.operand))
    raise ValueError("Unsupported mathematical expression")

@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression and show it in Windows Calculator."""
    try:
        tree = ast.parse(expression, mode="eval")
        result = safe_calculate(tree.body)

        # Open Windows Calculator
        subprocess.Popen("calc.exe")
        time.sleep(2)

        # Enter the expression into Calculator
        pyautogui.write(expression, interval=0.1)
        pyautogui.press("enter")
        time.sleep(1)

        return f"Calculation: {expression} = {result}"

    except Exception as error:
        return f"Calculation error: {error}"

# Register calculator tool with LLM
tools = [calculator]
llm_with_tools = llm.bind_tools(tools)

# Agent execution loop
def run_agent(question):
    messages = [
        HumanMessage(content=question)
    ]

    while True:
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            return response.content

        for tool_call in response.tool_calls:
            if tool_call["name"] == "calculator":
                result = calculator.invoke(tool_call["args"])
                messages.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id=tool_call["id"]
                    )
                )

# Run and test the agent
if __name__ == "__main__":
    print("Calculator AI Agent is ready!")
    question = input("Ask a calculation: ")
    answer = run_agent(question)
    print("\nAgent:", answer)

