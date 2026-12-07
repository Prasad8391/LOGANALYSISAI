import ollama

class RecommendationAgent:

    @staticmethod
    def recommend(root_cause):

        prompt = f"""
Root Cause Analysis:

{root_cause}

Provide:

1. Immediate Fix
2. Recovery Plan
3. Long-Term Prevention
4. Monitoring Improvements
5. Automation Opportunities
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