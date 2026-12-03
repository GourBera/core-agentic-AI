"""
LangSmith Tracing with LangChain - Complete Working Examples
This script demonstrates various tracing patterns with automatic LangSmith integration.
"""
import os
import sys
from pathlib import Path

# Configure paths
os.chdir(Path(__file__).parent)
with open('.env') as f:
    for line in f:
        if '=' in line and not line.startswith('#'):
            key, value = line.strip().split('=', 1)
            os.environ[key] = value

# Configure LangSmith - APAC region
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGSMITH_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = "financial-dashboard"
os.environ["LANGCHAIN_ENDPOINT"] = "https://apac.smith.langchain.com"

print("\n" + "=" * 80)
print("LangSmith Tracing Configuration")
print("=" * 80)
print(f"✓ Tracing Enabled: {os.environ['LANGCHAIN_TRACING_V2']}")
print(f"✓ Project: {os.environ['LANGCHAIN_PROJECT']}")
print(f"✓ Endpoint: {os.environ['LANGCHAIN_ENDPOINT']}")
print("=" * 80 + "\n")

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langchain_core.tools import tool
import time


# ============================================================================
# EXAMPLE 1: Simple LLM Call - Automatic Tracing
# ============================================================================
def example_1_simple_llm():
    """Simple LLM call with automatic LangSmith tracing."""
    print("\n" + "-" * 80)
    print("EXAMPLE 1: Simple LLM Call (Automatic Tracing)")
    print("-" * 80)
    
    llm = ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7,
    )
    
    messages = [
        SystemMessage(content="You are a financial advisor. Be concise."),
        HumanMessage(content="What are 3 key principles of personal finance?")
    ]
    
    print("Sending LLM request (will be traced to LangSmith)...")
    response = llm.invoke(messages)
    
    print(f"\n✓ Response received")
    print(f"Content preview: {str(response.content)[:150]}...")
    
    return response


# ============================================================================
# EXAMPLE 2: Chained Operations - Traced Through LangChain
# ============================================================================
def example_2_chained_operations():
    """Multiple LLM calls in sequence (each traced separately)."""
    print("\n" + "-" * 80)
    print("EXAMPLE 2: Chained LLM Operations")
    print("-" * 80)
    
    llm = ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7,
    )
    
    # Operation 1: Get market analysis
    print("Step 1: Analyzing market trends...")
    analysis_response = llm.invoke([
        HumanMessage(content="In one sentence, what's the current state of tech stocks?")
    ])
    
    # Operation 2: Generate recommendation
    print("Step 2: Generating recommendation...")
    recommendation_response = llm.invoke([
        HumanMessage(content=f"Based on this analysis: {str(analysis_response.content)[:100]}... what should an investor do?")
    ])
    
    print(f"✓ Chain completed with 2 traced LLM calls")
    return recommendation_response


# ============================================================================
# EXAMPLE 3: Tool-Based Workflow with Tracing
# ============================================================================
def example_3_tools_workflow():
    """Custom tools with automatic tracing."""
    print("\n" + "-" * 80)
    print("EXAMPLE 3: Tools Workflow")
    print("-" * 80)
    
    @tool
    def calculate_roi(investment: float, return_amount: float) -> float:
        """Calculate Return on Investment percentage."""
        roi = ((return_amount - investment) / investment) * 100
        return roi

    @tool
    def calculate_compound_interest(principal: float, rate: float, years: float) -> float:
        """Calculate compound interest."""
        return principal * (1 + rate) ** years

    # Use the tools
    print("Calculating ROI...")
    roi = calculate_roi(1000, 1500)
    
    print("Calculating compound interest...")
    compound = calculate_compound_interest(1000, 0.08, 5)
    
    print(f"✓ Tools executed and traced")
    print(f"  ROI: {roi}%")
    print(f"  Compound Interest: ${compound:.2f}")
    
    return {"roi": roi, "compound": compound}


# ============================================================================
# EXAMPLE 4: Agent with Tool Use - Full Tracing
# ============================================================================
def example_4_agent_with_tools():
    """Agent with tools and web search (fully traced)."""
    print("\n" + "-" * 80)
    print("EXAMPLE 4: Agent with Tool Use")
    print("-" * 80)
    
    llm = ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7,
    )
    
    # Create tools
    tools = [TavilySearch(max_results=3, search_depth="basic")]
    
    # Create agent
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="You are a financial research assistant. Find relevant information and provide clear insights.",
        debug=True,
    )
    
    print("Running agent with tool use...")
    result = agent.invoke({
        "messages": [{"role": "user", "content": "What are recent developments in AI regulation?"}]
    })
    
    final_message = result["messages"][-1].content if result["messages"] else "No response"
    print(f"✓ Agent execution completed and traced")
    print(f"Response preview: {str(final_message)[:150]}...")
    
    return result


# ============================================================================
# EXAMPLE 5: Batch Operations with Tracing
# ============================================================================
def example_5_batch_operations():
    """Process multiple queries with individual traces."""
    print("\n" + "-" * 80)
    print("EXAMPLE 5: Batch Operations")
    print("-" * 80)
    
    llm = ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7,
    )
    
    queries = [
        "What is inflation?",
        "How do bonds work?",
        "Explain diversification",
    ]
    
    results = []
    for i, query in enumerate(queries, 1):
        print(f"Processing query {i}/{len(queries)}: {query}")
        response = llm.invoke([HumanMessage(content=query)])
        results.append(response)
    
    print(f"✓ Processed {len(queries)} queries with individual traces")
    return results


# ============================================================================
# EXAMPLE 6: Error Handling with Tracing
# ============================================================================
def example_6_error_handling():
    """Demonstrate how errors are traced."""
    print("\n" + "-" * 80)
    print("EXAMPLE 6: Error Handling and Tracing")
    print("-" * 80)
    
    llm = ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7,
    )
    
    # Intentionally create a scenario with error handling
    try:
        # This will be traced
        response = llm.invoke([
            HumanMessage(content="If you encounter an error, explain it clearly")
        ])
        print(f"✓ Request completed successfully and traced")
    except Exception as e:
        print(f"✗ Error occurred (this is also traced): {e}")
    
    return response


# ============================================================================
# Main Execution
# ============================================================================
def main():
    """Run all examples."""
    
    examples = [
        ("Simple LLM Call", example_1_simple_llm, True),
        ("Chained Operations", example_2_chained_operations, True),
        ("Tools Workflow", example_3_tools_workflow, True),
        ("Agent with Tools", example_4_agent_with_tools, False),  # May need Ollama
        ("Batch Operations", example_5_batch_operations, True),
        ("Error Handling", example_6_error_handling, True),
    ]
    
    successful = 0
    failed = 0
    
    for name, example_func, should_run in examples:
        try:
            if should_run:
                example_func()
                successful += 1
            else:
                print(f"\n⚠️  Skipping {name} (requires running Ollama)")
        except KeyboardInterrupt:
            print("\n\n⚠️  Interrupted by user")
            break
        except Exception as e:
            print(f"\n✗ Error in {name}: {e}")
            failed += 1
        
        time.sleep(1)
    
    # Summary
    print("\n" + "=" * 80)
    print("LangSmith Tracing Summary")
    print("=" * 80)
    print(f"✓ Examples run: {successful}")
    if failed > 0:
        print(f"✗ Failed: {failed}")
    
    print(f"\n📊 View your traces at:")
    print(f"   https://apac.smith.langchain.com/o/160fb1d8-c541-4dc1-90d8-4938001bb691/projects/p/11660eef-8a40-4bc5-bb46-142366b93c52?tab=0")
    print(f"\n💡 All LLM calls, tools, and agents are automatically traced!")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()
