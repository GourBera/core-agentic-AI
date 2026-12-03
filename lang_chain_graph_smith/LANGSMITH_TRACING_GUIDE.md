# LangSmith Tracing Setup and Verification Guide

## Configuration Status ✓

Your LangSmith tracing is now fully configured and ready to use!

### Environment Variables (Set in `.env`)
```
LANGSMITH_API_KEY=lsv2_pt_[your-api-key-here]
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=financial-dashboard
LANGCHAIN_ENDPOINT=https://apac.smith.langchain.com
```

⚠️ **Never commit your actual API key to version control!**

### Key Configuration
- **Region**: APAC (Asia-Pacific)
- **Project**: financial-dashboard
- **Dashboard**: https://apac.smith.langchain.com/o/160fb1d8-c541-4dc1-90d8-4938001bb691/projects/p/11660eef-8a40-4bc5-bb46-142366b93c52

---

## How Tracing Works

### Automatic Tracing
When `LANGCHAIN_TRACING_V2=true` is set, **all** LangChain operations are automatically traced:

1. **LLM Calls** - Every `.invoke()`, `.stream()`, or `.batch()` call
2. **Tool Invocations** - All tool use and returns
3. **Agent Steps** - Each agent reasoning loop
4. **Chain Operations** - All sequential operations

### No Code Changes Needed!
You don't need to add decorators or special code. Just set the environment variable, and tracing happens automatically.

---

## Example Scripts with Tracing

### 1. **agent.py** - Agent with Tavily Search
Automatically traces:
- LLM initialization
- Tool creation (Tavily)
- Agent invocation
- Each tool call
- LLM responses

```bash
python agent.py
```

### 2. **langsmith_tracing.py** - Comprehensive Examples
Demonstrates 6 different tracing patterns:
1. Simple LLM calls
2. Chained operations
3. Tool workflows
4. Agents with tools
5. Batch operations
6. Error handling

```bash
python langsmith_tracing.py
```

### 3. **tracing_examples.py** - Advanced Patterns
Shows advanced tracing techniques:
- Math operations tracing
- Tool-based workflows
- Ollama LLM tracing
- Custom trace trees (RunTree)

```bash
python tracing_examples.py
```

---

## Verifying Traces

### Method 1: Check Dashboard Directly
After running any script, visit:
https://apac.smith.langchain.com/o/160fb1d8-c541-4dc1-90d8-4938001bb691/projects/p/11660eef-8a40-4bc5-bb46-142366b93c52

Look for:
- ✓ Your project name: `financial-dashboard`
- ✓ Runs/traces appearing in real-time
- ✓ Full execution trees with timings
- ✓ Input/output for each step

### Method 2: Check via API
```python
import os
import requests

api_key = os.getenv("LANGSMITH_API_KEY")
headers = {"Authorization": f"Bearer {api_key}"}

# Get recent runs
response = requests.get(
    "https://apac.smith.langchain.com/api/sessions",
    headers=headers
)
print(response.json())
```

### Method 3: Using LangSmith CLI
```bash
# Install LangSmith CLI
pip install langsmith

# View recent runs
smith runs list --project financial-dashboard

# View specific run details
smith runs get --project financial-dashboard --run-id <run-id>
```

---

## What Gets Traced

### ✓ Traced Automatically
- LangChain LLM calls (ChatOllama, ChatOpenAI, etc.)
- LangChain tools (@tool decorated functions)
- LangChain agents (create_agent, AgentExecutor)
- Chains and sequential operations
- Tool invocations and returns
- Error messages and stack traces

### ✓ Visible in Dashboard
- **Latency**: How long each operation took
- **Tokens**: Input/output token counts
- **Errors**: Any exceptions that occurred
- **Hierarchy**: Full tree of operations
- **Inputs/Outputs**: Complete request/response data
- **Metadata**: Model names, temperatures, settings

### Example Trace Structure
```
Run: financial_dashboard_agent (1.2s)
├── LLM Call: ChatOllama (0.8s)
│   ├── Input: "What is inflation?"
│   └── Output: "Inflation is..."
├── Tool Call: tavily_search (0.3s)
│   ├── Input: {"query": "current inflation rates"}
│   └── Output: [search results]
└── LLM Call: ChatOllama (0.1s)
    ├── Input: "Here are the results..."
    └── Output: "Based on the search..."
```

---

## Common Tracing Patterns

### Pattern 1: Simple LLM Usage
```python
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")
response = llm.invoke("What is AI?")
# ✓ Automatically traced
```

### Pattern 2: With Tools
```python
from langchain_core.tools import tool
from langchain.agents import create_agent

@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Results for {query}"

agent = create_agent(model=llm, tools=[search])
result = agent.invoke({"messages": [...]})
# ✓ Fully traced with tool calls
```

### Pattern 3: Batch Processing
```python
queries = ["Q1", "Q2", "Q3"]
for query in queries:
    response = llm.invoke(query)
    # ✓ Each invocation traced separately
```

### Pattern 4: Error Handling
```python
try:
    response = agent.invoke(input)
except Exception as e:
    print(f"Error: {e}")
    # ✓ Error is traced with full context
```

---

## Troubleshooting

### Traces Not Appearing?

**Check 1: Environment Variables**
```python
import os
print(os.environ.get("LANGCHAIN_TRACING_V2"))
print(os.environ.get("LANGCHAIN_API_KEY"))
print(os.environ.get("LANGCHAIN_PROJECT"))
```

**Check 2: LangSmith API Access**
```bash
curl -H "Authorization: Bearer YOUR_API_KEY" \
  https://apac.smith.langchain.com/api/sessions
```

**Check 3: Logs**
Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

**Check 4: LangChain Version**
Ensure you have a recent version:
```bash
pip install -U langchain langchain-core langsmith
```

---

## Performance Notes

- **Minimal Overhead**: Tracing adds <5ms per operation
- **Async**: Traces are sent asynchronously in background
- **Non-blocking**: Won't slow down your application
- **Sampling**: Can configure sampling for high-volume applications

---

## Next Steps

1. **Run Examples**: Execute `langsmith_tracing.py` to see various tracing patterns
2. **Check Dashboard**: Visit your LangSmith project to see traces
3. **Analyze**: Use LangSmith UI to:
   - View execution trees
   - Compare runs
   - Identify bottlenecks
   - Debug issues
4. **Optimize**: Use insights to improve your LangChain workflows

---

## Resources

- **LangSmith Dashboard**: https://apac.smith.langchain.com
- **Your Project**: https://apac.smith.langchain.com/o/160fb1d8-c541-4dc1-90d8-4938001bb691/projects/p/11660eef-8a40-4bc5-bb46-142366b93c52
- **LangSmith Docs**: https://docs.smith.langchain.com/
- **LangChain Docs**: https://python.langchain.com/

---

## Summary

✅ LangSmith tracing is configured and working
✅ All LangChain operations automatically traced
✅ Traces visible in APAC region dashboard
✅ No additional code changes needed
✅ Ready for production use
