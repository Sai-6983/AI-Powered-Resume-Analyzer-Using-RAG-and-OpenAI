
import streamlit as st 
from extract_resume import extract_resume
from skill_extractor import skill_extract,extract_experience
from extract_jd import extract_jd
from compare_skills import compare_skill,compare_experience
from llm_call import candidate_analyzer
from RAG.load import load_resources
from RAG.chunk import chunk
from RAG.vector_db import vector_db
from RAG.similarity_search import retrieve_context
from RAG.llm import generate_learning_roadmap 
folder_path=r"C:\Users\sai.krishna.sriram\OneDrive - Accenture\Desktop\Resume\data"
st.title("Resume Analyzer 😊😊🔥")

pdf_upload=st.file_uploader("resume",
                            type=['pdf'])
jd_text=st.text_area("Enter job discription",height=400)

button=st.button("submit")
skill_file=r'C:\Users\sai.krishna.sriram\OneDrive - Accenture\Desktop\Resume\data\skills.txt'

if button:
    if pdf_upload is None:
        st.error("upload resume")
    elif jd_text is None:
        st.error("")
    else:
        full_resume_text=extract_resume(pdf_upload)
        resume_skills=skill_extract(full_resume_text,skill_file)
        Job_role,requires_Experience,jd_skills=extract_jd(jd_text,skill_file)
        match_skills,missing_skills,skill_match_score=compare_skill(resume_skills, jd_skills)
        #llm_output=candidate_analyzer(Job_role,match_skills,missing_skills,skill_match_score)
        employee_experience=extract_experience(full_resume_text)
        suitable_based_on_experience=compare_experience(employee_experience,requires_Experience)
        documents = load_resources(folder_path)
        chunks = chunk(documents)
        vector_db(chunks)
        print("FAISS Index Created")
        #final_result=generate_learning_roadmap(missing_skills)
        final_result = generate_learning_roadmap(", ".join(sorted(missing_skills)))
        
    # st.subheader("Your Skills")s
    # st.write(resume_skills)
    # st.header("JD description")
    # st.subheader("role")
    # st.write(Job_role)
    # st.subheader("Experience")
    # st.write(Experience)
    # st.subheader("JD skills")
    # st.write(jd_skills)
    # st.subheader("matched skills")
    # st.write(match_skills)
    # st.subheader("suggestions to learn")
    # st.write(missing_skills)
#st.write(llm_output)
    st.write(final_result)


