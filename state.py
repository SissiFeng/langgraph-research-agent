"""TypedDict state definition for the LangGraph research agent."""

from typing import TypedDict, Annotated, Sequence
from pydantic import BaseModel, Field


class SearchResult(BaseModel):
    """Represents a single search result from the web."""
    title: str
    url: str
    snippet: str


class ResearchPlan(BaseModel):
    """Structured research plan with search queries and approach."""
    queries: Sequence[str] = Field(description="Search queries to gather information")
    focus_areas: Sequence[str] = Field(description="Key aspects to investigate")
    approach: str = Field(description="Overall research strategy")


class AgentState(TypedDict):
    """
    State passed between nodes in the research agent graph.
    
    Attributes:
        query: The original research question from the user
        plan: The research plan with search queries
        search_results: List of raw search results from web searches
        analysis: Key facts and insights extracted from search results
        report: The final written research report
        loop_count: Number of search-analysis cycles completed (max 3)
        needs_more_info: Whether additional searching is needed
    """
    query: str
    plan: ResearchPlan | None
    search_results: list[SearchResult]
    analysis: str
    report: str
    loop_count: int
    needs_more_info: bool
