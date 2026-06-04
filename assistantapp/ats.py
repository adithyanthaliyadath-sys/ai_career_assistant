def calculate_ats_score(data):

    score = 0

    strengths = []
    weaknesses = []
    suggestions = []

    # ---------- SKILLS ----------
    skills = data.get("skills", [])

    if len(skills) >= 5:
        score += 25
        strengths.append("Strong technical skills")

    else:
        weaknesses.append("Not enough technical skills")
        suggestions.append("Add more technical skills")

    # ---------- PROJECTS ----------
    projects = data.get("projects", [])

    if len(projects) >= 2:
        score += 25
        strengths.append("Good project experience")

    else:
        weaknesses.append("Few projects found")
        suggestions.append("Add more real-world projects")

    # ---------- EDUCATION ----------
    education = data.get("education", [])

    if education:
        score += 20
        strengths.append("Education details available")

    else:
        weaknesses.append("Education missing")

    # ---------- CERTIFICATIONS ----------
    certifications = data.get("certifications", [])

    if certifications:
        score += 15
        strengths.append("Has certifications")

    else:
        weaknesses.append("No certifications found")
        suggestions.append("Add certifications")

    # ---------- BONUS ----------
    important_skills = [
        "python",
        "django",
        "sql",
        "machine learning",
        "api"
    ]

    resume_skills = " ".join(skills).lower()

    matched = 0

    for skill in important_skills:
        if skill in resume_skills:
            matched += 1

    score += matched * 3

    # ---------- LIMIT ----------
    if score > 100:
        score = 100

    return {
        "score": score,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "suggestions": suggestions
    }