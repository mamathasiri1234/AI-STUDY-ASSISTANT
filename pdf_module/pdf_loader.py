from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path):
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    if not documents:
        print("❌ No content found in PDF")

    return documents