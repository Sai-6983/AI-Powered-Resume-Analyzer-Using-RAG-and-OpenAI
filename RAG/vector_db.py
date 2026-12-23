from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
#from chunk import chunks

def vector_db(chunks): 
    embeddings=OpenAIEmbeddings()
    vector_db=FAISS.from_documents(embedding=embeddings,documents=chunks)

    vector_db.save_local("FAISS_DB")
    return vector_db




"""FAISS does not use:
persist_directory=
and does not have:
persist()
Save FAISS Index
vectorstore.save_local("faiss_index")
This creates:
faiss_index/
├── index.faiss
└── index.pkl The index.pkl file stores metadata using Python's pickle serialization."""
