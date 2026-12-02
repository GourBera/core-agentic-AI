
- Pipeline (peer-to-peer, deterministic flow)
- Network (peer-to-peer, stochastic routing)
- Supervisor (orchestrator supervising agents)
- Hierarchical (nested control with upward handoff)


1. Define agent functions that accept a MessagesState and either print a handoff (pipeline) or return a Command(goto=...) for routing decisions (network, orchestrator patterns).
2. Build a StateGraph and register nodes with workflow.add_node(agent_fn).
3. Connect nodes using workflow.add_edge(START, "agent") and other edges for allowed transitions.
4. Compile the workflow: graph = workflow.compile().
5. Visualize the graph using MermaidDrawMethod.PYPPETEER and display the generated PNG.
6. Invoke the workflow: graph.invoke(input={}) and observe printed handoffs and state transitions.


### Pipeline (deterministic):
```
def l1_agent(state):
    print("started with l1_agent")
    next_node = "l2_agent"
    print(f"handed off to {next_node}")

workflow = StateGraph(MessagesState)
workflow.add_node(l1_agent); workflow.add_node(l2_agent); workflow.add_node(l3_agent)
workflow.add_edge(START, "l1_agent")
workflow.add_edge("l1_agent", "l2_agent")
workflow.add_edge("l2_agent", "l3_agent")
workflow.add_edge("l3_agent", END)
graph = workflow.compile()
graph.invoke(input={})
```

### Network (stochastic peer-to-peer):
```
def l1_agent(state) -> Command[Literal["l2_agent","l3_agent",END]]:
    next_node = random.choice(["l2_agent","l3_agent",END])
    print(f"handed off to {next_node}")
    return Command(goto=next_node)
# l2_agent and l3_agent similar with random choices
workflow = StateGraph(MessagesState)
workflow.add_node(l1_agent); workflow.add_node(l2_agent); workflow.add_node(l3_agent)
workflow.add_edge(START, "l1_agent")
graph = workflow.compile()
graph.invoke(input={})
```

### Supervisor (central orchestrator):
```
def supervisor(state) -> Command[Literal["l1_agent","l2_agent",END]]:
    next_node = random.choice(["l1_agent","l2_agent",END])
    print(f"supervisor handed off to {next_node}")
    return Command(goto=next_node)

def l1_agent(state) -> Command[Literal["supervisor"]]:
    return Command(goto="supervisor")

workflow = StateGraph(MessagesState)
workflow.add_node(supervisor); workflow.add_node(l1_agent); workflow.add_node(l2_agent)
workflow.add_edge(START, "supervisor")
graph = workflow.compile()
graph.invoke(input={})
```

### Hierarchical (nested control):
```
# Agents hand off between sibling and parent nodes
def l2_agent(state) -> Command[Literal["l1_agent","l4_agent","l5_agent"]]:
    next_node = random.choice(["l1_agent","l4_agent","l5_agent"])
    return Command(goto=next_node)
# Add l3_agent, l4_agent, l5_agent, then compile and invoke
```

### Visualization (Mermaid):
display(Image(graph.get_graph().draw_mermaid_png(draw_method=MermaidDrawMethod.PYPPETEER)))

### What to observe when running
- **Pipeline:** deterministic sequence with clear start → l1 → l2 → l3 → END and printed handoffs.
- **Network:** stochastic routing where agents pick next hops randomly, producing non-linear traces and possible cycles.
- **Supervisor:** a single orchestrator decides which worker to call; workers return control to the supervisor.
- **Hierarchical:** agents route between nested subordinates and parents, creating local loops and higher-level control.



