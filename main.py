"""Entry point for the LangGraph Research Agent.

This module provides a CLI interface to run the research agent
with custom queries. It demonstrates how to invoke the compiled graph.
"""

import argparse
import json
from typing import Any

from agent import create_research_agent, AgentState


def run_research(query: str) -> dict[str, Any]:
    """
    Run the research agent with a given query.
    
    Args:
        query: The research question to investigate
        
    Returns:
        Final state containing the research report
    """
    # Initialize the agent
    agent = create_research_agent()
    
    # Create initial state
    initial_state: AgentState = {
        "query": query,
        "plan": None,
        "search_results": [],
        "analysis": "",
        "report": "",
        "loop_count": 0,
        "needs_more_info": False
    }
    
    # Run the agent
    result = agent.invoke(initial_state)
    
    return result


def main():
    """Main entry point with CLI argument parsing."""
    parser = argparse.ArgumentParser(
        description="LangGraph Research Agent - Deep research with AI"
    )
    parser.add_argument(
        "query",
        nargs="?",
        default="What are the best practices for building AI agents?",
        help="Research question to investigate"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as JSON"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show intermediate state details"
    )
    
    args = parser.parse_args()
    
    print(f"🔍 Researching: {args.query}")
    print("-" * 50)
    
    # Run the research
    result = run_research(args.query)
    
    if args.verbose:
        # Show intermediate state details
        print("\n📊 Intermediate State:")
        print(f"  - Loop count: {result.get('loop_count', 0)}")
        print(f"  - Search results: {len(result.get('search_results', []))}")
        print(f"  - Analysis length: {len(result.get('analysis', ''))} chars")
    
    # Output the report
    if args.json:
        output = {
            "query": result["query"],
            "report": result["report"],
            "loop_count": result.get("loop_count", 0)
        }
        print(json.dumps(output, indent=2))
    else:
        print("\n" + "=" * 50)
        print(result["report"])
    
    print("\n✅ Research complete!")


if __name__ == "__main__":
    main()
