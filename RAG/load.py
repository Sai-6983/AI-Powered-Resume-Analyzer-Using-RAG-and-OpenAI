from langchain_community.document_loaders import PyPDFLoader
import os
import streamlit as st
# pdf_path=r"C:\Users\sai.krishna.sriram\OneDrive - Accenture\Desktop\Resume\data\awsgsg-intro.pdf"
# def load_pdf(pdf_path):
#     loading_pdf=PyPDFLoader(pdf_path)
#     doc=loading_pdf.load()
#     return doc

# doc=load_pdf(pdf_path)
# st.write(doc)

#folder_path=r"C:\Users\sai.krishna.sriram\OneDrive - Accenture\Desktop\Resume\data"

def load_resources(folder_path):
    all_doc=[]
    for file_name in os.listdir(folder_path):
        if file_name.lower().endswith('pdf'):
            file_path=os.path.join(folder_path,file_name)
            loader=PyPDFLoader(file_path)
            docs=loader.load()
            all_doc.extend(docs)
    return all_doc

# all_content=load_resources(folder_path)

# st.write("output")
# st.write(all_content)

