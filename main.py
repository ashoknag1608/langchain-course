from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

load_dotenv()

tavily = TavilyClient()
@tool
def search(query: str) -> str:
    """
    Tool that searches over the internet
    Args:
        query (str): The search query
    Returns:
        The result search
    """
    print(f"Searching for {query}...")
    #return "Tokyo weather is sunny"
    return tavily.search(query=query)

llm = ChatOpenAI(model_name="gpt-4o")
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Welcome to the agent!")
    result = agent.invoke({"messages": [HumanMessage(content="What is the weather in Tokyo?")]})
    print(result)
if __name__ == "__main__":
    main()
