import json
from typing import Any, Dict

from openai import OpenAI

from app.config import OPENAI_API_KEY, OPENAI_BASE_URL
from app.utils.prompts import ANSWER_PROMPT, EVALUATION_PROMPT


class GeminiService:
    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        from app.config import GEMINI_API_KEY, OPENAI_API_KEY, OPENAI_BASE_URL
        
        # Check if Google Gemini API key is configured
        if GEMINI_API_KEY:
            self.api_key = GEMINI_API_KEY
            self.base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
            self.model_name = "gemini-2.5-flash"
        else:
            self.api_key = api_key or OPENAI_API_KEY
            self.base_url = base_url or OPENAI_BASE_URL
            self.model_name = "meta/llama-3.1-70b-instruct"
            
        self.client = OpenAI(api_key=self.api_key, base_url=self.base_url) if self.api_key else None

    def generate_answer(self, question: str) -> str:
        if not self.client:
            return "Unable to generate an answer because the API key is not configured."

        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": ANSWER_PROMPT.format(question=question)}],
                temperature=0.2,
                top_p=0.7,
                max_tokens=1024,
                stream=False,
            )
            return response.choices[0].message.content or ""
        except Exception as exc:
            print(f"Error in GeminiService.generate_answer using model {self.model_name}: {exc}")
            return "Unable to generate an answer right now."

    def evaluate_reliability(self, question: str, answer: str, evidence: list[dict[str, str]]) -> Dict[str, Any]:
        if not self.client:
            return {
                "trust_score": 50,
                "label": "Uncertain",
                "reason": "Unable to confidently evaluate reliability.",
                "risk": "Medium",
            }

        evidence_text = "\n\n".join(
            f"Title: {item.get('title', '')}\nURL: {item.get('url', '')}\nSnippet: {item.get('snippet', '')}"
            for item in evidence
        )
        prompt = EVALUATION_PROMPT.format(
            question=question,
            answer=answer,
            evidence=evidence_text or "No evidence returned.",
        )
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                top_p=0.7,
                max_tokens=512,
                stream=False,
            )
            text = response.choices[0].message.content or ""
            try:
                # Strip markdown code blocks if present in the LLM response
                cleaned_text = text.strip()
                if cleaned_text.startswith("```json"):
                    cleaned_text = cleaned_text[7:]
                if cleaned_text.startswith("```"):
                    cleaned_text = cleaned_text[3:]
                if cleaned_text.endswith("```"):
                    cleaned_text = cleaned_text[:-3]
                cleaned_text = cleaned_text.strip()

                parsed = json.loads(cleaned_text)
                return {
                    "trust_score": int(parsed.get("trust_score", 50)),
                    "label": parsed.get("label", "Uncertain"),
                    "reason": parsed.get("reason", "Unable to confidently evaluate reliability."),
                    "risk": parsed.get("risk", "Medium"),
                }
            except json.JSONDecodeError as exc:
                print(f"JSON decode error in evaluate_reliability. Text was: {text}. Error: {exc}")
                return {
                    "trust_score": 50,
                    "label": "Uncertain",
                    "reason": "Unable to confidently evaluate reliability.",
                    "risk": "Medium",
                }
        except Exception as exc:
            print(f"Error in GeminiService.evaluate_reliability using model {self.model_name}: {exc}")
            return {
                "trust_score": 50,
                "label": "Uncertain",
                "reason": "Unable to confidently evaluate reliability.",
                "risk": "Medium",
            }
