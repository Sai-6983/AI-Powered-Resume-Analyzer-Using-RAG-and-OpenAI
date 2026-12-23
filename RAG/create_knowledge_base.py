from load import load_resources
from chunk import chunk
from vector_db import vector_db
folder_path=r"C:\Users\sai.krishna.sriram\OneDrive - Accenture\Desktop\Resume\data"
documents = load_resources(folder_path)
chunks = chunk(documents)
vector_db(chunks)
print("FAISS Index Created")
