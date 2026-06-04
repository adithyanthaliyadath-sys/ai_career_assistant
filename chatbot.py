class ResumeChatBot:

    def __init__(self, resume_text):
        self.text = resume_text.lower()

    def answer(self, question):

        q = question.lower()

        if "skill" in q:
            return self.get_skills()

        elif "job" in q or "career" in q:
            return self.get_career()

        else:
            return "Ask about skills or career suggestions."

    def get_skills(self):

        skills_db = [
            "python", "django", "flask",
            "sql", "html", "css",
            "javascript", "react"
        ]

        found = []

        for skill in skills_db:
            if skill in self.text:
                found.append(skill)

        return "Skills: " + ", ".join(found) if found else "No skills found."

    def get_career(self):

        if "django" in self.text:
            return "Backend Developer (Python/Django)"
        elif "react" in self.text:
            return "Frontend Developer"
        elif "machine learning" in self.text:
            return "AI/ML Engineer"
        else:
            return "Full Stack Developer (learn frameworks)"