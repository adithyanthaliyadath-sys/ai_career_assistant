from .jobs_data import JOBS


def recommend_jobs_semantic(resume_data):

    resume_skills = []

    # flatten + normalize skills
    for skill in resume_data.get("skills", []):

        skill = skill.lower()

        # split combined skills
        parts = skill.replace(",", " ").split()

        for p in parts:
            resume_skills.append(p.strip())

    recommendations = []

    for job in JOBS:

        matched = []

        for skill in job["skills"]:

            if skill.lower() in resume_skills:
                matched.append(skill)

        score = len(matched)

        if score > 0:

            recommendations.append({
                "title": job["title"],
                "description": job["description"],
                "matched_skills": matched,
                "score": score
            })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations