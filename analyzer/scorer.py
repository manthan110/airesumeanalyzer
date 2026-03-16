JOB_SKILLS = ["python", "django", "sql", "rest"]

def calculate_score(resume_skills):
    matched = set(resume_skills) & set(JOB_SKILLS)
    missing = list(set(JOB_SKILLS) - set(resume_skills))
    score = int((len(matched) / len(JOB_SKILLS)) * 100)
    return score, missing
