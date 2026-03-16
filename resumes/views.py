from django.shortcuts import render
from .forms import ResumeForm
from .resume_parser import extract_text
from analyzer.nlp_engine import clean_text
from analyzer.skill_matcher import extract_skills
from analyzer.scorer import calculate_score
from jobs.job_matcher import recommend_jobs

def upload_resume(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save()

            raw_text = extract_text(resume.file.path)
            cleaned_text = clean_text(raw_text)
            skills = extract_skills(cleaned_text)

            score, missing_skills = calculate_score(skills)
            jobs = recommend_jobs(skills)

            return render(request, 'result.html', {
                'score': score,
                'skills': skills,
                'missing_skills': missing_skills,
                'jobs': jobs
            })
    else:
        form = ResumeForm()

    return render(request, 'upload.html', {'form': form})
