"""
Pydantic models for structured data used by agents and tools.
"""

from pydantic import BaseModel, Field
from typing import List, Optional

class SearchResult(BaseModel):
    """Represents a single search result from Brave Search."""
    title: str = Field(..., description="The title of the search result.")
    url: str = Field(..., description="The URL of the search result.")
    description: str = Field(..., description="A brief description of the search result.")
    score: Optional[float] = Field(None, description="The relevance score of the search result.")

class SearchResults(BaseModel):
    """Represents a list of search results."""
    results: List[SearchResult] = Field(..., description="A list of search results.")

class EmailDraft(BaseModel):
    """Represents an email draft to be created in Gmail."""
    to: str = Field(..., description="The recipient's email address.")
    subject: str = Field(..., description="The subject of the email.")
    body: str = Field(..., description="The body of the email.")
