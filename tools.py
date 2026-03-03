"""Tool definitions for the LangGraph research agent.

These tools are designed to be mockable for demo purposes without real API keys.
"""

import os
from typing import TypeAlias
from pydantic import BaseModel

from state import SearchResult, ResearchPlan


# Type alias for tool outputs
ToolOutput: TypeAlias = str | list[SearchResult] | ResearchPlan


def web_search(query: str) -> list[SearchResult]:
    """
    Search the web for information related to the query.
    
    Uses a mock implementation when no API key is available.
    In production, this would integrate with Brave Search or Tavily.
    
    Args:
        query: The search query string
        
    Returns:
        List of SearchResult objects with title, url, and snippet
    """
    # Check for API key - use mock if not available
    api_key = os.environ.get("BRAVE_API_KEY") or os.environ.get("TAVILY_API_KEY")
    
    if not api_key:
        return _mock_search(query)
    
    # Production implementation would go here
    return _mock_search(query)


def _mock_search(query: str) -> list[SearchResult]:
    """Mock search results for demo purposes without API keys."""
    # Generate realistic-looking mock data based on query
    mock_results = [
        SearchResult(
            title=f"Understanding {query.split()[0]}: A Comprehensive Guide",
            url=f"https://example.com/guide-{query.split()[0]}",
            snippet=f"This comprehensive guide explores the fundamentals of {query}..."
        ),
        SearchResult(
            title=f"Latest Research on {query.split()[0]}",
            url=f"https://example.com/research-{query.split()[0]}",
            snippet=f"Recent studies have revealed new insights into {query}..."
        ),
        SearchResult(
            title=f"{query.title()} - Wikipedia Overview",
            url=f"https://en.wikipedia.org/wiki/{query.replace(' ', '_')}",
            snippet=f"{query.title()} is a topic of significant interest and debate..."
        ),
    ]
    return mock_results


def summarize_text(text: str) -> str:
    """
    Summarize a body of text into concise key points.
    
    Uses a mock implementation when no LLM API key is available.
    In production, this would use GPT-4 or similar for summarization.
    
    Args:
        text: The text to summarize
        
    Returns:
        A concise summary of the key points
    """
    api_key = os.environ.get("OPENAI_API_KEY")
    
    if not api_key:
        return _mock_summarize(text)
    
    # Production implementation would use OpenAI API
    return _mock_summarize(text)


def _mock_summarize(text: str) -> str:
    """Mock summarization for demo purposes."""
    # Extract first few sentences as a simple mock summary
    sentences = text.split('. ')
    summary = '. '.join(sentences[:3])
    if len(sentences) > 3:
        summary += "..."
    return f"[MOCK SUMMARY] Key insights from the research: {summary}"


def extract_facts(results: list[SearchResult]) -> ResearchPlan:
    """
    Extract key facts and generate a research plan from search results.
    
    In production, this would use an LLM to analyze results and create a plan.
    
    Args:
        results: List of search results to analyze
        
    Returns:
        ResearchPlan with queries, focus areas, and approach
    """
    # Mock implementation - creates a reasonable plan based on results
    queries = [f"detailed information about {r.title}" for r in results[:2]]
    focus_areas = ["key concepts", "practical applications", "recent developments"]
    
    return ResearchPlan(
        queries=queries,
        focus_areas=focus_areas,
        approach="Multi-source verification with priority on authoritative sources"
    )
