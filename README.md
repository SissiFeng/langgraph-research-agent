# LangGraph Deep Research Agent

A production-quality multi-agent research system built with LangGraph, demonstrating advanced agentic AI patterns including state management, conditional edges, tool orchestration, and structured output generation.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-0.0.20+-green.svg)
![License](https://img.shields.io/badge/License-MIT-orange.svg)

## Overview

This project implements a **Deep Research Agent** that autonomously investigates complex topics through a pipeline of specialized nodes. The agent can loop back for additional research when initial results are insufficient, demonstrating true agentic reasoning.

### What It Does

Given a research question (e.g., "What are the best practices for building AI agents?"), the agent:

1. **Plans** - Creates a structured research strategy with search queries
2. **Searches** - Executes web searches using the planned queries
3. **Analyzes** - Synthesizes findings and evaluates result quality
4. **Writes** - Generates a comprehensive research report
5. **Reviews** - Performs final quality check

## Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          LangGraph Research Agent                        │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐            │
│   │ planner │───▶│  search │───▶│ analyze │───▶│  write  │───▶ END    │
│   └─────────┘    └─────────┘    └─────────┘    └─────────┘            │
│        │                              │              ▲                   │
│        │                              ▼              │                   │
│        │                         ┌─────────┐         │                   │
│        │                         │ review  │─────────┘                   │
│        │                         └─────────┘                             │
│        │                              │                                  │
│        │              ┌──────────────┴──────────────┐                  │
│        │              │   Conditional Edge Router    │                  │
│        │              │   (max 3 research loops)     │                  │
│        │              │                              │                  │
│        │              │   needs_more_info = true    │                  │
│        │              │        └──────────┐          │                  │
│        │              │                   ▼          │                  │
│        │              │   "search_node" ◀────────────┘                  │
│        │              │                              │                  │
│        │              │   needs_more_info = false   │                  │
│        │              │        ┌──────────┐          │                  │
│        │              │                   ▼          │                  │
│        │              └──────▶ "write_node" ──────────┘                  │
│        │                                                                 │
│        │                                                                 │
│   Initial State                                                        │
│   ┌─────────────────────────────────────────────────────────────────┐  │
│   │ query: str | plan: ResearchPlan | search_results: []          │  │
│   │ analysis: str | report: str | loop_count: int | needs_more    │  │
│   └─────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘

                                    │
                                    ▼
                          
┌─────────────────────────────────────────────────────────────────────────┐
│                              Tool Layer                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   ┌─────────────────┐  ┌──────────────────┐  ┌────────────────────┐ │
│   │   web_search    │  │  summarize_text   │  │   extract_facts    │ │
│   │   (mock/real)   │  │    (mock/real)    │  │    (mock/real)     │ │
│   └─────────────────┘  └──────────────────┘  └────────────────────┘ │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

## Key Design Decisions

### 1. Typed State with TypedDict
```python
class AgentState(TypedDict):
    query: str
    plan: ResearchPlan | None
    search_results: list[SearchResult]
    analysis: str
    report: str
    loop_count: int
    needs_more_info: bool
```
- Full type safety across all nodes
- IDE autocompletion and static analysis support

### 2. Conditional Edges for Research Loop
```python
def should_continue(state: AgentState) -> Literal["search_node", "write_node"]:
    if state.get("needs_more_info", False):
        return "search_node"  # Loop back
    return "write_node"      # Proceed to writing
```
- Implements max-3-loops logic via loop counter
- True agentic behavior: agent decides when to stop researching

### 3. Pydantic Models for Structured Output
```python
class ResearchPlan(BaseModel):
    queries: Sequence[str]
    focus_areas: Sequence[str]
    approach: str
```
- Validates data at boundaries
- Easy serialization/deserialization

### 4. Mockable Tools
- Tools check for API keys and fall back to mock implementations
- Demo runs without any API keys
- Production ready: swap mocks for real implementations

## Skills Demonstrated

| Skill | Implementation |
|-------|----------------|
| **LangGraph** | StateGraph, conditional edges, node orchestration |
| **Type Safety** | TypedDict, Pydantic, full type hints |
| **Agentic AI** | Research loop with max iterations |
| **Tool Integration** | Mockable tools with real API support |
| **Architecture** | Clean separation of concerns |
| **Documentation** | Comprehensive README and docstrings |

## Installation

```bash
# Clone or navigate to the project
cd ~/projects/portfolio/langgraph-research-agent

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Usage (Demo Mode - No API Keys Required)

```bash
# Run with default query
python main.py

# Run with custom query
python main.py "What is LangGraph and how does it work?"

# Output as JSON
python main.py "Your question here" --json

# Verbose mode (show intermediate state)
python main.py --verbose
```

### Production Usage (With Real API Keys)

```bash
# Set environment variables
export OPENAI_API_KEY="your-openai-key"
export BRAVE_API_KEY="your-brave-search-key"  # Optional

# Run the agent
python main.py "Your research question"
```

## Project Structure

```
langgraph-research-agent/
├── agent.py          # Main LangGraph definition with all nodes
├── tools.py          # Tool definitions (search, summarize, extract)
├── state.py          # TypedDict state and Pydantic models
├── main.py           # CLI entry point
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Code Highlights

### Node Functions (Clean & Documented)
```python
def planner_node(state: AgentState) -> AgentState:
    """
    Create a research plan based on the user's query.
    
    The planner analyzes the research question and generates:
    - Search queries to gather initial information
    - Focus areas to investigate
    - Overall research strategy
    """
    # Implementation...
```

### Conditional Edge Logic
```python
graph.add_conditional_edges(
    "analyze",
    should_continue,
    {
        "search_node": "search",  # Continue searching
        "write_node": "write"      # Proceed to writing
    }
)
```

## Example Output

```
🔍 Researching: What are the best practices for building AI agents?
--------------------------------------------------

==================================================
# Research Report: What are the best practices for building AI agents?

## Executive Summary
[MOCK SUMMARY] Key insights from the research...

## Research Approach
Start with broad overview, then dive into specific aspects

## Key Findings

### Overview
[MOCK SUMMARY] Key insights from the research...

### Focus Areas Explored
- definition and overview
- key concepts and terminology
- practical applications
- current trends and future outlook

## Conclusion
This research provides a comprehensive overview of...

---
*Generated by LangGraph Research Agent*

✅ Research complete!
```

## Extending the Agent

### Adding New Tools
```python
# In tools.py
def my_new_tool(input_data: str) -> str:
    """Description of what the tool does."""
    # Implementation
    return result
```

### Adding New Nodes
```python
# In agent.py
def new_node(state: AgentState) -> AgentState:
    """Description of the new node."""
    # Process state
    return {"key": value}

# Add to graph
graph.add_node("new_node", new_node)
```

### Integrating Real APIs
Replace mock functions in `tools.py` with actual API calls:

```python
def web_search(query: str) -> list[SearchResult]:
    # Production: use Brave Search, Tavily, or SerpAPI
    client = BraveSearch(api_key=os.environ["BRAVE_API_KEY"])
    results = client.search(query)
    return [SearchResult(**r) for r in results]
```

## Requirements

- Python 3.10+
- langgraph >= 0.0.20
- langchain >= 0.1.0
- pydantic >= 2.0

## License

MIT License - Feel free to use this in your own projects!

## Credits

Built with [LangGraph](https://langchain-ai.github.io/langgraph/) - The framework for building stateful, agentic applications with LLMs.
