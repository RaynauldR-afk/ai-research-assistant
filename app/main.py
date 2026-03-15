
import streamlit as st
from document_loader import load_document     #reads and extracts text from the pdf
from vector_store import create_vector_store  #converts texts into embeddings and store them
from llm_engine import create_qa_chain        #connects the AI nodel for answering questions

st.little("AI Research Assistant")            #Creates the web page title

uploaded_file=st.file_uploader("Upload PDF")  #Create file upload button

if uploaded_file:                             #Check if the user uploaded a file
    with open("temp.pdf", "wb") as f:         #Save the uploaded file. temp.pdf is the file name. wb means write binary
        f.write(uploaded_file.read())         #write file contents to temp.pdf

    docs=load_document("temp.pdf")            #loads the document

    vectorstore=create_vector_store(docs)     #create vector database. Converts text into embeddings
                                              #embedding is numerical reprentation of text
                                              #The embeddings are stored in FAISS, a vector database
    
    
    qa_chain= create_qa_chain(vectorstore)    #Create the AI question answer chain whereby it connects vector database to LLM

    question=st.text_input("Ask a question")  #create question input field

    if question:                              #Check if user asked a question
        answer = qa_chain.run(question)       #Run the AI model
        st.write(answer)                      #display the answer