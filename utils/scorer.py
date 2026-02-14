def calculate_match_score(candidate_skills,job_skills):
    if not job_skills:
        return 0
    matched = candidate_skills.intersection(job_skills)
    score = (len(matched) / len(job_skills))*100
    return round(score,2)