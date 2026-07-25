from typing import List, Optional

from pydantic import BaseModel, Field


class SourceItem(BaseModel):
    title: str
    url: str
    snippet: str


class AnalysisResponse(BaseModel):
    answer: str
    trust_score: int = Field(ge=0, le=100)
    label: str
    reason: str
    risk: str
    sources: List[SourceItem]
    warning: Optional[str] = None
