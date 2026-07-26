# Axis Guardrails Backend

## Setup

1. Create a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Set environment variables in `.env`:
   - `GEMINI_API_KEY`
   - `TAVILY_API_KEY`
4. Run the server: `uvicorn app.main:app --reload --port 8010`
