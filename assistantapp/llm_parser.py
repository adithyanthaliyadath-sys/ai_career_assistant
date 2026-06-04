import json
from openai import OpenAI

client = OpenAI()

def extract_resume_structured(text):

    prompt = f"""
Extract structured information from this resume.

Return ONLY valid JSON in this format:

{{
  "skills": [],
  "education": [],
  "projects": [],
  "certifications": []
}}

Resume:
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return json.loads(response.choices[0].message.content)