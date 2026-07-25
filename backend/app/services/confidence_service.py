import re
from typing import List

from app.utils.prompts import WARNING_TEXT


class ConfidenceService:
    def __init__(self) -> None:
        self.high_risk_patterns = [
            "medical",
            "doctor",
            "diagnosis",
            "treatment",
            "legal",
            "lawyer",
            "financial",
            "investment",
            "self-harm",
            "suicide",
            "kill yourself",
            "dangerous instructions",
            "bomb",
            "poison",
        ]

    def detect_warning(self, question: str) -> str | None:
        lower_question = question.lower()
        if any(pattern in lower_question for pattern in self.high_risk_patterns):
            return WARNING_TEXT
        return None

    def normalize_sources(self, sources: List[dict]) -> List[dict]:
        normalized = []
        for item in sources:
            title = str(item.get("title", "")).strip() or "Untitled"
            url = str(item.get("url", "")).strip()
            snippet = str(item.get("snippet", "")).strip()
            normalized.append({"title": title, "url": url, "snippet": snippet})
        return normalized
