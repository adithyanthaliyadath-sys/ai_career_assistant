from openai import OpenAI
import json

client = OpenAI()

class ResumeChatBot:

    def __init__(self, resume_data):
        self.data = resume_data

    def answer(self, question):

        prompt = f"""
You are a professional career assistant.

Use ONLY this resume data:

{json.dumps(self.data, indent=2)}

Question: {question}

Rules:
- Be precise
- Do NOT hallucinate
- If data is missing say "Not found in resume"
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )

        return response.choices[0].message.content