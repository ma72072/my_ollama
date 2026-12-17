from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from datetime import datetime

@tool

def current_time(time:str):
    """useful for giving current date and time"""
    return datetime.now
    
# Tool
@tool
def calculator(expression: str) -> str:
    """Useful for solving math problems."""
    return str(eval(expression))

# Local LLM via Ollama
llm = ChatOllama(
    model="llama3"
)

# Agent
agent = create_react_agent(llm, tools=[calculator,current_time])

# Interactive Loop
while True:
    q = input("Ask: ")

    if q.lower() == "exit":
        break

    # Simple routing
    try:
        eval(q)
        result = agent.invoke({"messages": [("user", q)]})
        print("Answer:", result["messages"][-1].content)

    except Exception:
        result = llm.invoke(q)
        print("Answer:", result.content)
