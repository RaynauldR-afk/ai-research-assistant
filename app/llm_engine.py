from langchain_community.chat_models import ChatOpenAI
from langchain_classic.chains import RetrievalQA

def create_qa_chain(vectorstore):

    llm=ChatOpenAI(
        temperature=0,
        model="gpt-3.5-turbo"
    )

    qa_chain=RetrievalQA.from_chain_type(
        llm,
        retriever=vectorstore.as_retriever()
    )

    return qa_chain