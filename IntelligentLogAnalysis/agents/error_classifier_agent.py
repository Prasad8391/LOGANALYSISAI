import ollama

class ErrorClassifierAgent:

    @staticmethod
    def classify(logs):

        prompt = f"""
Analyze logs and identify failures.

Logs:
{logs}

Classify into:

1. Database
2. Network
3. Memory
4. Configuration
5. Authentication
6. Application
7. Connection

Provide structured output.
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