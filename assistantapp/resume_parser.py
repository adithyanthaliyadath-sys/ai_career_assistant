import re


# ---------- CLEAN SINGLE LINE ----------
def clean_text(line):

    line = line.replace("•", "")
    line = line.replace("-", "")
    line = line.strip()

    return line


# ---------- SPLIT PDF TEXT INTO LINES ----------
def get_lines(text):

    text = text.replace("\r", "\n")

    lines = []

    for line in text.split("\n"):

        line = clean_text(line)

        if len(line) > 2:
            lines.append(line)

    return lines


# ---------- MAIN RESUME PARSER ----------
def extract_resume_structured(text):

    lines = get_lines(text)

    skills = []
    education = []
    certifications = []
    projects = []

    current_section = None

    stop_words = [
        "summary",
        "objective",
        "profile",
        "experience",
        "internship",
        "languages",
        "contact",
        "phone",
        "email"
    ]

    for line in lines:

        lower = line.lower().strip()

        # ---------- STOP INVALID SECTIONS ----------
        if any(word in lower for word in stop_words):
            current_section = None
            continue

        # ---------- SECTION HEADINGS ----------
        if lower in [
            "skills",
            "technical skills",
            "key skills"
        ]:
            current_section = "skills"
            continue

        elif lower in [
            "education",
            "academic qualification"
        ]:
            current_section = "education"
            continue

        elif lower in [
            "project",
            "projects",
            "academic projects",
            "personal projects"
        ]:
            current_section = "projects"
            continue

        elif lower in [
            "certification",
            "certifications",
            "courses"
        ]:
            current_section = "certifications"
            continue

        # ---------- PROJECTS ----------
        if current_section == "projects":

            # keep only short project names
            if 1 <= len(line.split()) <= 6:

                bad_words = [
                    "problem",
                    "communication",
                    "teamwork",
                    "development",
                    "logical",
                    "maintainable",
                    "adapt",
                    "strong ability"
                ]

                if not any(word in lower for word in bad_words):
                    projects.append(line)

        # ---------- CERTIFICATIONS ----------
        elif current_section == "certifications":

            if 1 <= len(line.split()) <= 8:
                certifications.append(line)

        # ---------- SKILLS ----------
        elif current_section == "skills":

            if len(line.split()) <= 5:
                skills.append(line)

        # ---------- EDUCATION ----------
        elif current_section == "education":

            education.append(line)

    return {
        "skills": list(set(skills)),
        "education": list(set(education)),
        "projects": list(set(projects)),
        "certifications": list(set(certifications)),
    }


# ---------- BACKWARD COMPATIBILITY ----------
def parse_resume(text):
    return extract_resume_structured(text)