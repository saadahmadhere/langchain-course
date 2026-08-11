from dotenv import load_dotenv

load_dotenv();

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_anthropic import ChatAnthropic
from tavily import TavilyClient

tavily = TavilyClient()


@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching from {query}")
    return tavily.search(query=query)
    return "New Delhi weather is sunny"

llm = ChatAnthropic(model="claude-sonnet-4-5-20250929")
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result =  agent.invoke({"messages": HumanMessage(content="What is the weather in New Delhi")})
    print(result)

if __name__ == "__main__":
    main()
