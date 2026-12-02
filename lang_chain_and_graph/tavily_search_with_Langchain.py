import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch


load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")


def tavily_tool():
    """Create a Tavily search tool from langchain_tavily."""
    return TavilySearch(
        max_results=5,
        search_depth="basic",
        topic="general",
    )


def local_llm():
    """Create a local chat model instance using Ollama."""
    return ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0.7,
    )


def create_agent_with_tools():
    """Create an agent with Tavily search tool and local LLM."""
    llm = local_llm()
    tools = [tavily_tool()]
    return create_agent(
        model=llm,
        tools=tools,
        system_prompt=(
            "You are a helpful assistant that searches the web using Tavily when needed. "
            "Use the search tool to find relevant information and provide comprehensive answers."
        ),
        debug=True,
    )


def main():
    if not TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY is missing. Set it in your environment or .env file.")

    print("Initializing Tavily search with local LLM...")
    print(f"Using model: {OLLAMA_MODEL}")
    print(f"Ollama endpoint: {OLLAMA_BASE_URL}")

    agent_executor = create_agent_with_tools()

    queries = [
        "What are the latest developments in AI safety?",
        "Tell me about recent Python 3.13 features",
    ]

    for query in queries:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        print('='*60)

        try:
            response = agent_executor.invoke(
                {"messages": [{"role": "user", "content": query}]}
            )
            final_message = response["messages"][-1].content
            print(f"\nAgent Response:\n{final_message}")
        except Exception as e:
            print(f"Error: {e}")
            print("Make sure Ollama is running and the model is available.")


if __name__ == "__main__":
    main()
