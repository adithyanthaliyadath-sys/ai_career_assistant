import re

def clean_list(block):

    if not block:
        return []

    # normalize separators
    block = block.replace("\n", ",").replace("•", ",").replace("|", ",")

    items = [x.strip() for x in block.split(",")]

    # remove junk
    cleaned = [
        i for i in items
        if i and len(i) > 1 and i not in ["skills", "education", "projects", "certifications"]
    ]

    return cleaned


def parse_resume(text):

    text = text.lower()

    def extract(pattern):
        match = re.search(pattern, text, re.DOTALL)
        return match.group(1) if match else ""

    skills = clean_list(extract(r"skills(.*?)(education|projects|certifications|$)"))
    education = clean_list(extract(r"education(.*?)(skills|projects|certifications|$)"))
    projects = clean_list(extract(r"projects(.*?)(skills|education|certifications|$)"))
    certifications = clean_list(extract(r"certifications?(.*?)(skills|education|projects|$)"))

    return {
        "skills": skills,
        "education": education,
        "projects": projects,
        "certifications": certifications,
    }