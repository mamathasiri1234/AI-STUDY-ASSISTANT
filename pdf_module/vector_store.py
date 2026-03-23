from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings

def create_vector_store(docs):
    if not docs:
        raise ValueError("❌ Docs are empty")

    embeddings = OllamaEmbeddings(model="llama3")

    return FAISS.from_documents(docs, embeddings)