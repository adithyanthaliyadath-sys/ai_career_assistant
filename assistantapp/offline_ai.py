class OfflineResumeAI:
    def __init__(self, data):
        self.data = data

    def answer(self, question):
        q = question.lower()

        if "skill" in q:
            skills = self.data.get("skills", [])
            skills = [s for s in skills if s and len(s) > 1 and s.lower() not in ["nan", "none"]]
            return "Your skills: " + ", ".join(skills) if skills else "No skills found"

        if "education" in q:
            edu = self.data.get("education", [])
            edu = [e for e in edu if e and len(e) > 1]
            return "Your education: " + ", ".join(edu) if edu else "No education found"

        if "project" in q:
            projects = self.data.get("projects", [])
            projects = [p for p in projects if p and len(p) > 1]
            return "Your projects: " + ", ".join(projects) if projects else "No projects found"

        if "certification" in q:
            certs = self.data.get("certifications", [])
            certs = [c for c in certs if c and len(c) > 1]
            return "Your certifications: " + ", ".join(certs) if certs else "No certifications found"

        return "Ask about skills, education, projects, or certifications."