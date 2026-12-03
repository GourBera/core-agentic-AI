"""
LangSmith Tracing Examples - Demonstrates tracing with various LangChain workflows
"""
import os
from dotenv import load_dotenv
from langsmith import trace, RunTree
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
import time

# Load environment variables
load_dotenv()

# Configure LangSmith - APAC region
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = "financial-dashboard"
os.environ["LANGCHAIN_ENDPOINT"] = "https://apac.smith.langchain.com"

print("=" * 70)
print("LangSmith Configuration")
print("=" * 70)
print(f"✓ Tracing enabled: {os.getenv('LANGCHAIN_TRACING_V2')}")
print(f"✓ Project: {os.getenv('LANGCHAIN_PROJECT')}")
print(f"✓ Endpoint: {os.getenv('LANGCHAIN_ENDPOINT')}")
print(f"✓ API Key set: {bool(os.getenv('LANGSMITH_API_KEY'))}")
print("=" * 70)


# Example 1: Simple function tracing with @trace decorator
@trace(name="math_operations")
def traced_math_operations():
    """Example of simple tracing with @trace decorator."""
    @trace(name="add_operation")
    def add(x, y):
        time.sleep(0.1)
        return x + y

    @trace(name="multiply_operation")
    def multiply(x, y):
        time.sleep(0.1)
        return x * y

    result1 = add(5, 3)
    result2 = multiply(result1, 2)
    return result2


# Example 2: Tool-based tracing with custom tools
@trace(name="tool_based_workflow")
def traced_tool_workflow():
    """Example of tracing with custom tools."""
    
    @tool
    def calculate_tax(amount: float, tax_rate: float = 0.1) -> float:
        """Calculate tax on an amount."""
        return amount * tax_rate

    @tool
    def apply_discount(amount: float, discount_percent: float = 10) -> float:
        """Apply discount to an amount."""
        return amount * (1 - discount_percent / 100)

    tools = [calculate_tax, apply_discount]
    
    # Simulate tool usage
    original_amount = 100.0
    discounted = apply_discount(original_amount, 15)
    tax = calculate_tax(discounted, 0.1)
    final_amount = discounted - tax
    
    return {
        "original": original_amount,
        "after_discount": discounted,
        "tax": tax,
        "final": final_amount
    }


# Example 3: LLM tracing with Ollama
@trace(name="ollama_llm_tracing")
def traced_ollama_llm():
    """Example of tracing LLM calls with Ollama."""
    llm = ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "mistral"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7,
    )
    
    messages = [
        {"role": "system", "content": "You are a financial advisor. Keep responses concise."},
        {"role": "user", "content": "What are the top 3 tips for personal finance?"}
    ]
    
    response = llm.invoke(messages)
    return response


# Example 4: Agent with tracing
@trace(name="agent_with_tracing")
def traced_agent_workflow():
    """Example of tracing an agent with tools."""
    llm = ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "mistral"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7,
    )
    
    tools = [TavilySearch(max_results=3, search_depth="basic")]
    
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="You are a helpful financial research assistant.",
        debug=True,
    )
    
    result = agent.invoke({
        "messages": [{"role": "user", "content": "What's the current state of the crypto market?"}]
    })
    
    return result


# Example 5: Custom trace tree for complex workflows
def traced_complex_workflow():
    """Example of building a custom trace tree for complex workflows."""
    
    with RunTree(
        name="complex_financial_analysis",
        run_type="chain",
        inputs={"ticker": "AAPL", "analysis_type": "technical"}
    ) as root:
        
        # Sub-trace 1: Data collection
        with root.create_child(
            name="collect_market_data",
            run_type="tool"
        ) as data_child:
            time.sleep(0.5)
            data_child.outputs = {"data_points": 100, "time_range": "1Y"}
        
        # Sub-trace 2: Analysis
        with root.create_child(
            name="perform_analysis",
            run_type="llm"
        ) as analysis_child:
            time.sleep(0.5)
            analysis_child.outputs = {"signal": "bullish", "confidence": 0.75}
        
        # Sub-trace 3: Report generation
        with root.create_child(
            name="generate_report",
            run_type="chain"
        ) as report_child:
            time.sleep(0.3)
            report_child.outputs = {"report_format": "PDF", "pages": 5}
        
        root.outputs = {
            "recommendation": "BUY",
            "target_price": 185.50,
            "analysis_complete": True
        }


def main():
    """Run all tracing examples."""
    
    examples = [
        ("1. Math Operations (Simple Tracing)", traced_math_operations),
        ("2. Tool Workflow (Tool-based Tracing)", traced_tool_workflow),
        ("3. Ollama LLM (LLM Tracing)", traced_ollama_llm),
        ("4. Agent Workflow (Agent Tracing)", traced_agent_workflow),
        ("5. Complex Workflow (Custom Trace Tree)", traced_complex_workflow),
    ]
    
    for name, example_func in examples:
        print(f"\n{'=' * 70}")
        print(f"Running: {name}")
        print('=' * 70)
        
        try:
            result = example_func()
            print(f"✓ Success")
            if isinstance(result, dict):
                for key, value in result.items():
                    if not str(value).startswith("<"):
                        print(f"  {key}: {str(value)[:100]}")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        time.sleep(1)
    
    print(f"\n{'=' * 70}")
    print("All examples completed!")
    print(f"Check LangSmith for traces: {os.getenv('LANGCHAIN_ENDPOINT')}/o/160fb1d8-c541-4dc1-90d8-4938001bb691/projects/p/11660eef-8a40-4bc5-bb46-142366b93c52")
    print('=' * 70)


if __name__ == "__main__":
    main()
