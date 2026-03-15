from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OpenAIEmbeddings

def create_vector_store(documents):

    embeddings=OpenAIEmbeddings()

    vectorstore=FAISS.from_documents(
        documents,
        embeddings
    )

    return vectorstore