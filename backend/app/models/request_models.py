from typing import List, Optional

from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    answer: Optional[str] = Field(default=None, max_length=4000)
    sources: Optional[List[str]] = Field(default=None)
