
from langchain_community.document_loaders import PyPDFLoader

def load_document(path):

    loader = PyPDFLoader(path)
    pages = loader.load()

    return pages