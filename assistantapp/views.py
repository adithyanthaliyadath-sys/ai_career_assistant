from django.shortcuts import render, get_object_or_404

from .forms import ResumeForm
from .models import Resume

from .utils import extract_text_from_pdf
from .resume_parser import extract_resume_structured

from .offline_ai import OfflineResumeAI
from .recommender import recommend_jobs_semantic
from .ats import calculate_ats_score


# =========================================================
# HOME
# =========================================================
def home(request):

    return render(
        request,
        "assistantapp/home.html"
    )


# =========================================================
# UPLOAD RESUME
# =========================================================
def upload_resume(request):

    form = ResumeForm(
        request.POST or None,
        request.FILES or None
    )

    if request.method == "POST" and form.is_valid():

        # SAVE RESUME
        resume = form.save()

        # EXTRACT PDF TEXT
        text = extract_text_from_pdf(
            resume.resume.path
        )

        print("\n========== RAW RESUME TEXT ==========\n")
        print(text)
        print("\n=====================================\n")

        # PARSE STRUCTURED DATA
        data = extract_resume_structured(text)

        print("\n========== PARSED DATA ==========\n")
        print(data)
        print("\n=================================\n")

        # SAVE PARSED DATA
        resume.skills = data.get("skills", [])
        resume.education = data.get("education", [])
        resume.projects = data.get("projects", [])
        resume.certifications = data.get("certifications", [])

        resume.save()

        # ATS ANALYSIS
        ats = calculate_ats_score(data)

        return render(
            request,
            "assistantapp/dashboard.html",
            {
                "resume": resume,
                "analysis": data,
                "ats": ats
            }
        )

    return render(
        request,
        "assistantapp/upload.html",
        {
            "form": form
        }
    )


# =========================================================
# CHAT WITH RESUME
# =========================================================
def chat_resume(request, resume_id):

    resume = get_object_or_404(
        Resume,
        id=resume_id
    )

    # USE DATABASE DATA
    data = {
        "skills": resume.skills or [],
        "education": resume.education or [],
        "projects": resume.projects or [],
        "certifications": resume.certifications or []
    }

    bot = OfflineResumeAI(data)

    response = None
    question = ""

    if request.method == "POST":

        question = request.POST.get(
            "question",
            ""
        )

        response = bot.answer(question)

    return render(
        request,
        "assistantapp/chat.html",
        {
            "resume": resume,
            "question": question,
            "response": response
        }
    )


# =========================================================
# JOB RECOMMENDATION
# =========================================================
def job_recommendation(request, resume_id):

    resume = get_object_or_404(
        Resume,
        id=resume_id
    )

    data = {
        "skills": resume.skills or [],
        "education": resume.education or [],
        "projects": resume.projects or [],
        "certifications": resume.certifications or []
    }

    jobs = recommend_jobs_semantic(data)

    return render(
        request,
        "assistantapp/jobs.html",
        {
            "resume": resume,
            "jobs": jobs
        }
    )