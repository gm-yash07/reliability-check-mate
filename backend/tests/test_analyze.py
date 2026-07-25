import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import app


class AnalyzeEndpointTests(unittest.TestCase):
    def setUp(self) -> None:
        from fastapi.testclient import TestClient

        self.client = TestClient(app)

    def test_health_check(self) -> None:
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["service"], "Axis Guardrails Backend")

    def test_analyze_returns_standardized_payload(self) -> None:
        response = self.client.post(
            "/api/analyze",
            json={"question": "Who invented Python?"},
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertIn("answer", payload)
        self.assertIn("trust_score", payload)
        self.assertIn("label", payload)
        self.assertIn("reason", payload)
        self.assertIn("risk", payload)
        self.assertIn("sources", payload)


if __name__ == "__main__":
    unittest.main()
