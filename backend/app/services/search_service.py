import os
from typing import Any, Dict, List

import httpx

from app.config import TAVILY_API_KEY


class SearchService:
    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key or TAVILY_API_KEY
        self.base_url = "https://api.tavily.com/search"

    def search(self, query: str) -> List[Dict[str, Any]]:
        if not self.api_key:
            return []

        payload = {
            "api_key": self.api_key,
            "query": query,
            "search_depth": "basic",
            "max_results": 3,
            "include_domains": ["wikipedia.org", "britannica.com", "nature.com", "who.int", "gov"],
        }
        try:
            response = httpx.post(self.base_url, json=payload, timeout=12.0)
            response.raise_for_status()
            data = response.json()
            results = data.get("results") or []
            return [
                {
                    "title": result.get("title", "Untitled"),
                    "url": result.get("url", ""),
                    "snippet": result.get("content", result.get("snippet", "")),
                }
                for result in results[:3]
            ]
        except Exception:
            return []
