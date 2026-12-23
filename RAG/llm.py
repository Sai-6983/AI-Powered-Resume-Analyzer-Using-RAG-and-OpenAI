from langchain_openai import ChatOpenAI
from RAG.similarity_search import retrieve_context

llm = ChatOpenAI(
    model="gpt-6-luna"
)


def generate_learning_roadmap(skill):

    context = retrieve_context(skill)

    prompt = f"""
    You are a technical trainer.

    Skill:
    {skill}

    Reference Material:
    {context}

    Generate:

    1. Learning roadmap
    2. Recommended certifications
        - Strictly recommend only the Skill specific certifications.
    3. Practice projects
    4. Interview preparation topics

    Format the response neatly.
    """

    response = llm.invoke(prompt)

    return response.content