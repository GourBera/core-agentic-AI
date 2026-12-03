import os
from pathlib import Path
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch

# Load environment and configure LangSmith
load_dotenv()

# Configure LangSmith with automatic tracing
os.environ["LANGCHAIN_TRACING_V2"] = os.getenv("LANGCHAIN_TRACING_V2", "true")
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT", "core AI")
os.environ["LANGCHAIN_ENDPOINT"] = os.getenv("LANGCHAIN_ENDPOINT", "https://smith.langchain.com")

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")


def tavily_tool():
    """Create a Tavily search tool from langchain_tavily with automatic tracing."""
    return TavilySearch(
        max_results=5,
        search_depth="basic",
        topic="general",
    )


def local_llm():
    """Create a local chat model instance using Ollama with automatic tracing."""
    return ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0.7,
    )


def create_agent_with_tools():
    """Create an agent with Tavily search tool and local LLM.
    
    All LLM calls and tool invocations are automatically traced to LangSmith
    when LANGCHAIN_TRACING_V2=true.
    """
    llm = local_llm()
    tools = [tavily_tool()]
    return create_agent(
        model=llm,
        tools=tools,
        system_prompt=(
            "You are a helpful financial research assistant that searches the web using Tavily when needed. "
            "Use the search tool to find relevant information and provide comprehensive answers."
        ),
        debug=True,
    )


def run_agent(query: str):
    """Run the agent with automatic LangSmith tracing."""
    if not TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY is missing. Set it in your environment or .env file.")

    print("Initializing Tavily search with local LLM and LangSmith tracing...")
    print(f"Using model: {OLLAMA_MODEL}")
    print(f"Ollama endpoint: {OLLAMA_BASE_URL}")
    print(f"LangSmith Project: {os.getenv('LANGCHAIN_PROJECT')}")
    print(f"LangSmith Endpoint: {os.getenv('LANGCHAIN_ENDPOINT')}")
    print(f"Tracing Enabled: {os.getenv('LANGCHAIN_TRACING_V2')}")

    agent_executor = create_agent_with_tools()

    print(f"\n{'='*60}")
    print(f"Query: {query}")
    print('='*60)

    try:
        # This invoke call and all sub-operations will be automatically traced to LangSmith
        response = agent_executor.invoke(
            {"messages": [{"role": "user", "content": query}]}
        )
        final_message = response["messages"][-1].content
        print(f"\nAgent Response:\n{final_message}")
        return final_message
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure Ollama is running and the model is available.")
        raise


def main():
    # Test queries that will be traced
    test_queries = [
        "What are the latest developments in AI safety?",
        "Tell me about recent Python 3.13 features",
    ]

    print("\n" + "=" * 70)
    print("LangChain Agent with Automatic LangSmith Tracing")
    print("=" * 70)

    for query in test_queries:
        try:
            run_agent(query)
            print()
        except Exception as e:
            print(f"Failed to run agent: {e}\n")

    print("=" * 70)
    print("✓ All traces have been sent to LangSmith!")
    print("View them at: https://apac.smith.langchain.com/o/160fb1d8-c541-4dc1-90d8-4938001bb691/projects/p/11660eef-8a40-4bc5-bb46-142366b93c52?tab=0")
    print("=" * 70)


if __name__ == "__main__":
    main()
