import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
DB_PATH = "db/faiss_index"

def create_index(chunks):
    db = FAISS.from_documents(chunks, embeddings)
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    db.save_local(DB_PATH)
    return db

def load_index():
    return FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)
