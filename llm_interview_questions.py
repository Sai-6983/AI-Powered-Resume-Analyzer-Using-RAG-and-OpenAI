from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


llm = ChatOpenAI(model="gpt-4o-mini")


prompt = PromptTemplate.from_template("""
Generate 10 interview questions.

Job Role:
{job_role}

Matched Skills:
{matching_skills}

Difficulty:
Intermediate
""")


def generate_questions(
    job_role,
    matching_skills
):

    response = llm.invoke(
        prompt.format(
            job_role=job_role,
            matching_skills=matching_skills
        )
    )

    return response.content