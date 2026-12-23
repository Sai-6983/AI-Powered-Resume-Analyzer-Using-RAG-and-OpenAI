from langchain_classic.text_splitter import RecursiveCharacterTextSplitter

#from load import doc
def chunk(doc):
    splitter=RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks=splitter.split_documents(doc)
    return chunks



#(doc)#doce is output of load.py
# def clean(doc):
#     text=doc.page_content.encode('utf-8','ignore').decode('utf-8')
#     doc.page_content=text
# cleaned_chunks = [clean(chunk) for chunk in chunks]
# for chunk in chunks:
#     print(chunk,end="\n\n")