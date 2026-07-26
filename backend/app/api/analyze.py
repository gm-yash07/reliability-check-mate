from fastapi import APIRouter, HTTPException

from app.models.request_models import AnalyzeRequest
from app.models.response_models import AnalysisResponse, SourceItem
from app.services.confidence_service import ConfidenceService
from app.services.gemini_service import GeminiService
from app.services.search_service import SearchService

router = APIRouter()


gemini_service = GeminiService()
search_service = SearchService()
confidence_service = ConfidenceService()


@router.get("/")
def health_check() -> dict[str, str]:
    return {"status": "running", "service": "Axis Guardrail Backend"}


@router.post("/api/analyze", response_model=AnalysisResponse)
def analyze(request: AnalyzeRequest) -> AnalysisResponse:
    try:
        question = request.question.strip()
        if not question:
            raise HTTPException(status_code=400, detail="Question cannot be empty.")

        # Determine if we should generate the answer or use custom user-provided answer
        if request.answer is not None and request.answer.strip():
            answer = request.answer.strip()
        else:
            answer = gemini_service.generate_answer(question)

        # Determine if we should use search_service or custom user-provided sources
        if request.sources is not None and len(request.sources) > 0:
            sources = []
            for i, src in enumerate(request.sources):
                if src.strip():
                    sources.append({
                        "title": f"Provided Evidence {i + 1}",
                        "url": "",
                        "snippet": src.strip()
                    })
        else:
            sources = search_service.search(question)

        evaluation = gemini_service.evaluate_reliability(question, answer, sources)
        normalized_sources = [SourceItem(**item) for item in confidence_service.normalize_sources(sources)]

        warning = confidence_service.detect_warning(question)
        return AnalysisResponse(
            answer=answer,
            trust_score=int(evaluation.get("trust_score", 50)),
            label=evaluation.get("label", "Uncertain"),
            reason=evaluation.get("reason", "Unable to confidently evaluate reliability."),
            risk=evaluation.get("risk", "Medium"),
            sources=normalized_sources,
            warning=warning,
        )
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to analyze the request.") from exc
