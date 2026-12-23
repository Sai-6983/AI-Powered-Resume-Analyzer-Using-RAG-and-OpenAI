# from langchain_community.document_loaders import PyPDFLoader
pdf_path=r"C:\Users\sai.krishna.sriram\OneDrive - Accenture\Desktop\Resume\resume_pdf\Sai_krishna_sriram_resume..pdf"
from pypdf import PdfReader  
def extract_resume(pdf_path):
    full_resume_text=""
    pdf_read=PdfReader(pdf_path)
    for text in pdf_read.pages:
        full_resume_text+=text.extract_text()+"\n"
    return full_resume_text
#print(extract_resume(pdf_path))
    

# """Tool	                 Purpose
# pypdf                 	Python library for reading, extracting, splitting, merging, and manipulating PDF files
# PyPDFLoader (LangChain)	A document loader that uses a PDF parser (typically pypdf) and converts PDF content into LangChain Document objects"""
