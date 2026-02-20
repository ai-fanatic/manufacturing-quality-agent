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
