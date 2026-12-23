import re
def compare_skill(resume_skills,jd_skills):
    resume_skills=set(resume_skills)
    jd_skills=set(jd_skills)
    
    match_skills=resume_skills.intersection(jd_skills)
    missing_skills=jd_skills.difference(resume_skills)
    skill_match_score=calculate_skill_score(list(match_skills),len(list(jd_skills))
)
    
    return match_skills , missing_skills,skill_match_score

def calculate_skill_score(
    matched_skills,
    total_jd_skills
):

    if total_jd_skills == 0:
        return 0

    return round(
        (
            len(matched_skills)
            / total_jd_skills
        ) * 100,
        2
    )
    
def compare_experience(employee_experience,requires_Experience):
    requires_Experience=re.search(r"\d",requires_Experience) #requires_Experience is str(0-2)
    requires_Experience=float(requires_Experience.group())
    experience=float(requires_Experience)-float(employee_experience)
    if experience<=0:
        return "Experience matched/greate than required"
    else:
        return "Experience Not matched"