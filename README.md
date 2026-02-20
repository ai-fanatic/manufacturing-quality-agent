# Manufacturing Quality Inspector Agent 🤖🏭

An AI-powered agent that analyzes production line data, identifies quality issues, generates inspection reports, and triggers corrective actions for manufacturing defects.

## Overview

This agent is built using **UiPath OpenAI Agents** framework and demonstrates how AI agents can be integrated into manufacturing quality control workflows.

## Use Case: Production Line Quality Monitoring

### Problem
Manufacturing plants need real-time quality inspection to:
- Detect defects early in the production process
- Reduce scrap and rework costs
- Maintain consistent quality standards
- Meet regulatory compliance requirements

### Solution
The Manufacturing Quality Inspector Agent:
1. **Monitors** production line status in real-time
2. **Analyzes** quality data and defect patterns
3. **Generates** detailed inspection reports
4. **Recommends** corrective actions based on severity
5. **Executes** corrective actions (alerts, maintenance tickets, production halts)

---

## 🔄 Framework Comparison: UiPath OpenAI Agents vs UiPath LangChain (LangGraph)

UiPath offers **two** Python-based agent frameworks for building and deploying AI agents to Automation Cloud. Here's how they differ:

| Feature | **UiPath OpenAI Agents** | **UiPath LangChain (LangGraph)** |
|---------|--------------------------|----------------------------------|
| **Underlying SDK** | OpenAI Agents SDK | LangChain/LangGraph |
| **Architecture** | Lightweight, automated agent loops | Explicit graph-based workflows |
| **Complexity** | Simple, minimal boilerplate | Higher, requires graph definition |
| **State Management** | Built-in agent memory | Manual state handling in graph nodes |
| **Human-in-the-Loop** | Limited native support | Full HITL via UiPath Action Center |
| **Tool Definition** | Python decorators (`@tool`) | LangGraph tool binding |
| **Use Case Fit** | Quick agent prototypes, OpenAI-first | Complex multi-step workflows, enterprise |
| **Learning Curve** | Low | Medium-High |
| **Customization** | Limited to OpenAI patterns | Full control over flow logic |

### When to Use Which?

**Use UiPath OpenAI Agents when:**
- ✅ You want rapid prototyping
- ✅ Your agent follows straightforward task → tool → response patterns
- ✅ You're primarily using OpenAI models
- ✅ You need minimal configuration

**Use UiPath LangChain (LangGraph) when:**
- ✅ You need complex multi-branch workflows
- ✅ You require human approval at specific steps (HITL)
- ✅ You need to combine multiple LLMs or custom logic
- ✅ You need fine-grained control over agent state
- ✅ You're building enterprise-grade orchestrations

### Code Comparison

#### UiPath OpenAI Agents (This Project)
```python
from uipath_openai_agents import agent, tool

@tool
def get_production_status(line_id: str) -> str:
    """Get production status"""
    return json.dumps({...})

AGENT_INSTRUCTIONS = """You are a Quality Inspector..."""

agent.run(AGENT_INSTRUCTIONS)
```

#### UiPath LangChain (LangGraph)
```python
from langgraph.graph import StateGraph
from uipath_langchain import bind_uipath_tools

# Define state
class AgentState(TypedDict):
    messages: list
    quality_data: dict

# Define nodes
def analyze_quality(state: AgentState):
    # Custom logic
    return {"quality_data": {...}}

# Build graph
graph = StateGraph(AgentState)
graph.add_node("analyze", analyze_quality)
graph.add_edge("__start__", "analyze")
graph.add_edge("analyze", "__end__")
```

---

## Features

- ✅ Real-time production line monitoring
- ✅ Defect categorization (dimensional, surface, assembly, material, functional)
- ✅ Severity assessment (critical, major, minor)
- ✅ Automated report generation
- ✅ Corrective action triggers
- ✅ Integration with UiPath Automation Cloud

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    UiPath Automation Cloud                   │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────┐   │
│  │        Manufacturing Quality Inspector Agent         │   │
│  │  ┌─────────────────────────────────────────────┐    │   │
│  │  │              OpenAI Agents SDK               │    │   │
│  │  └─────────────────────────────────────────────┘    │   │
│  │                        │                              │   │
│  │  ┌──────────┐ ┌──────────┐ ┌───────────────────┐   │   │
│  │  │Production│ │ Quality  │ │ Corrective Action │   │   │
│  │  │  Status  │ │   Data   │ │     Engine        │   │   │
│  │  └──────────┘ └──────────┘ └───────────────────┘   │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
           │                    │                 │
           ▼                    ▼                 ▼
    ┌────────────┐      ┌────────────┐    ┌────────────┐
    │ MES System │      │  QMS DB    │    │  Alert    │
    │            │      │            │    │  System    │
    └────────────┘      └────────────┘    └────────────┘
```

## Available Tools

| Tool | Description |
|------|-------------|
| `get_production_status` | Get current production metrics for a line |
| `get_quality_data` | Retrieve quality inspection data |
| `create_inspection_report` | Generate formal quality reports |
| `trigger_corrective_action` | Execute corrective actions |

## Example Usage

### Check Production Status
```json
{
  "line_id": "line_1"
}
```

### Get Quality Data
```json
{
  "line_id": "line_1",
  "hours": 8
}
```

### Generate Report
```json
{
  "line_id": "line_1",
  "defects": [...]
}
```

### Trigger Corrective Action
```json
{
  "defect_id": "DEF-001",
  "action_type": "halt_production"
}
```

## Installation

```bash
# Create project directory
mkdir manufacturing-quality-agent
cd manufacturing-quality-agent

# Initialize with uv
uv init . --python 3.11
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Add UiPath OpenAI Agents
uv add uipath-openai-agents

# Generate agent
uipath new manufacturing-quality-agent
```

## Configuration

1. Set up your `.env` file:
```bash
OPENAI_API_KEY=sk-your-api-key-here
```

2. Authenticate with UiPath:
```bash
uipath auth
```

## Running the Agent

### Local Development
```bash
uipath run agent '{"messages": "Analyze quality for line_1"}'
```

### Deploy to UiPath Cloud
```bash
uipath pack
uipath publish --my-workspace
uipath invoke agent '{"messages": "Analyze quality for line_1"}'
```

## Manufacturing Context

### Defect Categories
- **Dimensional**: Parts outside specified tolerance
- **Surface**: Scratches, dents, discoloration
- **Assembly**: Missing or misaligned components
- **Material**: Material inconsistencies
- **Functional**: Part fails intended function

### Severity Levels
- **Critical**: Production must stop immediately
- **Major**: Limited continued production allowed
- **Minor**: Correct at next maintenance window

## References

- [UiPath OpenAI Agents Documentation](https://uipath.github.io/uipath-python/openai-agents/)
- [UiPath LangChain Python SDK](https://github.com/UiPath/uipath-langchain-python)
- [UiPath Python SDK](https://github.com/UiPath/uipath-python)

## Future Enhancements

- [ ] Connect to real MES (Manufacturing Execution System) APIs
- [ ] Integrate with computer vision for automated inspection
- [ ] Add predictive analytics for defect prevention
- [ ] Connect to maintenance scheduling systems
- [ ] Add regulatory compliance reporting (ISO 9001, FDA 21 CFR Part 11)

## License

MIT License - Feel free to use and modify for your manufacturing needs.

---

Built with 🤖 using [UiPath OpenAI Agents](https://uipath.github.io/uipath-python/openai-agents/)
