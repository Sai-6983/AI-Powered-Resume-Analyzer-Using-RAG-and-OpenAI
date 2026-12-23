from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


llm = ChatOpenAI(model="gpt-4o-mini")

prompt = PromptTemplate.from_template("""
You are a career mentor.

Missing Skills:
{missing_skills}

Provide:

1. Roadmap
2. Learning Resources
3. Certificationss
4. Project Ideas

Return in bullet points.
""")


def generate_recommendations(missing_skills):

    response = llm.invoke(
        prompt.format(
            missing_skills=missing_skills
        )
    )

    return response.content