
import re
from skill_extractor import load_skills,skill_file

def extract_jd_skills(jd_text,skill_file):
    
    jd_text=re.sub("[-_]","",jd_text).lower()
    required_skills=[]
    skills=load_skills(skill_file)
    for skill in skills:
        pattern=rf"\b{re.escape(skill)}\b"
        if re.search(pattern,jd_text):
            required_skills.append(skill)
    return required_skills

def extract_position(text):
    patterns=[
        #r"looking for a (.*?)\.",
        r"hiring (.*?)\.",
        r"position[:]+ (.*?)[\n.]",
        r"role[:]+ (.*?)\.[\n\.]",
        r"job title[:]+\s*(.*?)[\n.]"
    ]
    for pattern in patterns:
        job_role=re.search(pattern,text)
        if job_role:
            return job_role.group(1)
    return "Role details not found"

def extract_experience(text):
    # patterns=[
    #     r"(\d+[-]?)\+?\d?\s*years",
        
    # ]
    
    required_experienc=re.search(
        r"(\d+\s*[-–—]?\+?\d?)\s*years",
        text,re.IGNORECASE
    )
    if required_experienc:
        return required_experienc.group(1)
    else:
        return "Experience Not found"
    
        
def extract_jd(jd_text,skill_file):
    jd_text=jd_text.lower()
    jd_text=re.sub("[-_]","",jd_text).lower()
    Job_role=extract_position(jd_text)
    Required_skills=extract_jd_skills(jd_text,skill_file)
    Experience=extract_experience(jd_text)
    return Job_role,Experience,Required_skills