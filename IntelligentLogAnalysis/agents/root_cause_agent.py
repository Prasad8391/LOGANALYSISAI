import ollama

class RootCauseAgent:

    @staticmethod
    def analyze(
        classified_errors,
        kb_context
    ):

        prompt = f"""
You are an expert SRE.

Classified Errors:
{classified_errors}

Historical Incidents:
{kb_context}

Determine:

1. Root Cause
2. Severity
3. Impact

Generate RCA Report.
"""

        response = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        )

        return response["message"]["content"]