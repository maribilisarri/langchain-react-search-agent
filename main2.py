from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
import os
from langsmith import traceable
from typing import List
from pydantic import BaseModel, Field
load_dotenv()
from langchain_tavily import TavilySearch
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
    print(f"Searching for {query}")
    #return "Tokyo weather is sunny"
    return tavily.search(query=query)

#llm = ChatOllama
llm = ChatOllama(temperature=0,model="llama3.2:latest")
tools = [search]
agent = create_agent(model=llm,tools=tools)

def main():
    print("Hello from langchain-react-search-agent!")
    result = agent.invoke({"messages":HumanMessage(content="search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details")})
    print(result)


if __name__ == "__main__":
    main()
