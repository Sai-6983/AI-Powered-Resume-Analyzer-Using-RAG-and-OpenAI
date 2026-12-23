from langchain_classic.vectorstores import FAISS
from langchain_classic.embeddings import OpenAIEmbeddings 

# embeddings = OpenAIEmbeddings() 
# db = FAISS.load_local(
#         "FAISS_DB",
#         embeddings,
#         allow_dangerous_deserialization=True
#     )
# def retrieve_context(query):

#     docs = db.similarity_search(
#         query,
#         k=3
#     )
#     # context = "\n\n".join(
#     #     doc.page_content
#     #     for doc in docs
#     # )

#     return docs
    
    
 
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings


embeddings = OpenAIEmbeddings()

db = FAISS.load_local(
    "FAISS_DB",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = db.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3}
)


def retrieve_context(query):

    docs = retriever.invoke(query)

    # context = "\n\n".join(
    #     doc.page_content
    #     for doc in docs
    # )

    return docs
    
    