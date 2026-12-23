from langchain_openai import ChatOpenAI
from langchain_classic.prompts import PromptTemplate


llm=ChatOpenAI(model="gpt-6-luna")

def candidate_analyzer(job_role,matching_skills,missing_skills,ats_score):
    prompt="""
    you are a IT expert recuter
    job role: {job_role}
    matched skills: {matching_skills}
    missing skills:{missing_skills}
    ATS score: {ats_score}
    
    provide:
    1.strength
    2.weekness
    3.recommendiations"""
    
    Template=PromptTemplate(template=prompt,input_variables=['job_role','matching_skills','missing_skills','ats_score'])
    llm_chain= Template | llm
    
    response = llm_chain.invoke({
        "job_role": job_role,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "ats_score": ats_score
    })

    return response.content




# prompt = PromptTemplate.from_template("""
# You are an expert IT recruiter.

# Job Role:
# {job_role}

# Matched Skills:
# {matching_skills}

# Missing Skills:
# {missing_skills}

# Projects:
# {projects}

# Experience:
# {experience}

# Education:
# {education}

# ATS Score:
# {ats_score}

# Provide:

# 1. Candidate Strengths
# 2. Candidate Weaknesses
# 3. Hiring Recommendation
# 4. Skills to Learn
# 5. Resume Improvement Suggestions
# """)


# def analyze_candidate(
#     job_role,
#     matching_skills,
#     missing_skills,
#     projects,
#     experience,
#     education,
#     ats_score,
# ):
    
#     formatted_prompt = prompt.format(
#         job_role=job_role,
#         matching_skills=matching_skills,
#         missing_skills=missing_skills,
#         projects=projects,
#         experience=experience,
#         education=education,
#         ats_score=ats_score,
#     )

#     response = llm.invoke(formatted_prompt)

#     return response.content