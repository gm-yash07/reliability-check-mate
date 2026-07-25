ANSWER_PROMPT = """Answer the following question in under 120 words.\n\nQuestion:\n{question}\n\nOnly answer the question.\nDo not mention confidence.\nDo not include citations.\n"""

EVALUATION_PROMPT = """You are an AI Reliability Evaluator.\n\nCompare the AI answer with the evidence below.\n\nReturn ONLY JSON.\n\n{{\n \"trust_score\":0-100,\n \"label\":\"Certain | Uncertain | Needs Verification\",\n \"reason\":\"\",\n \"risk\":\"Low | Medium | High\"\n}}\n\nNo markdown.\nNo explanation outside JSON.\n\nQuestion:\n{question}\n\nAI Answer:\n{answer}\n\nEvidence:\n{evidence}\n"""

WARNING_TEXT = "This information should not replace professional advice."
