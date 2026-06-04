def analyze_resume_local(text):

    text = text.lower()

    skill_db = [
        "python", "django", "flask",
        "sql", "html", "css",
        "javascript", "react",
        "machine learning"
    ]

    found = []

    for skill in skill_db:
        if skill in text:
            found.append(skill)

    if found:
        skills_text = ", ".join(found)
    else:
        skills_text = "No major skills detected"

    return f"""
LOCAL AI RESUME ANALYSIS

Skills Found:
{skills_text}

Suggestion:
Improve missing skills and build 2–3 real projects.
"""