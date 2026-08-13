from typing import List
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_anthropic import ChatAnthropic
from langchain_tavily import TavilySearch

class Source(BaseModel):
    """Schema for a source used byt the agent"""
    url:str = Field(description="The URL of the source")

class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer:str = Field(description="The agent's answer to the query")
    sources: List[Source] = Field(default_factory=list, description="List of sources used to generate the answer")

llm = ChatAnthropic(model="claude-sonnet-4-5-20250929")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)

def main():
    print("Hello from langchain-course!")
    result =  agent.invoke({"messages": HumanMessage(content="seach for 4 jobs postings for a senior frontend engineer not requiring more than 5 years of experience in India and in Dubai/UAE on linkedin")})
    print(result)

if __name__ == "__main__":
    main()
