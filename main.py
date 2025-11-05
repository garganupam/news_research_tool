import streamlit as st
import pickle
import time
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEndpointEmbeddings,HuggingFaceEndpoint,ChatHuggingFace
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.messages import HumanMessage


import os
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.chains.retrieval import create_retrieval_chain  # removed: module not available / not needed

from dotenv import load_dotenv

load_dotenv()

st.title("News Research Tool")
st.sidebar.title("News Article URLs")

urls=[]

for i in range(3):
    url = st.sidebar.text_input(f"URL {i+1}")
    urls.append(url)
    
process_url_clicked = st.sidebar.button("Process URLs")  

file_path="faiss_store.pkl"  

main_placeholder = st.empty()

llm = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-mpnet-base-v2",  # Hugging Face embedding model through api
    task="feature-extraction"
)


if process_url_clicked:
    loader=WebBaseLoader(urls)
    main_placeholder.text("Data Loading Started..........")
    data=loader.load()
    
    # Split data
    text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=200
    )
    main_placeholder.text("Text Splitter Started.........")
    docs = text_splitter.split_documents(data)
    
    # Create embeddings
    
    embeddings = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2",  # Hugging Face embedding model through api
    task="feature-extraction"
    )
    main_placeholder.text("Embedding vector started building.........")
    vector_store = FAISS.from_documents(docs,embeddings)
    time.sleep(2)
    
    #save the FAISSS index to a pickle file
    
    with open(file_path,"wb") as f:
        pickle.dump(vector_store,f)
    
query=main_placeholder.text_input("Question : ")

if query:
    if os.path.exists(file_path):
        with open(file_path,"rb") as f:
            vector_store=pickle.load(f)
            docs = vector_store.similarity_search(query, k=3)
            context = "\n\n".join([doc.page_content for doc in docs])
            # st.subheader("Retrieved Chunks:")
            # for i, doc in enumerate(docs):
            #     st.write(f"**Chunk {i+1}:** {doc.page_content[:300]}...")

            
            
            hf_llm = HuggingFaceEndpoint(
            repo_id="HuggingFaceH4/zephyr-7b-beta",
            temperature=0.5,
            max_new_tokens=1000
            )

            # Wrap it in ChatHuggingFace
            llm = ChatHuggingFace(llm=hf_llm)
    
            # Create prompt template
            prompt = ChatPromptTemplate.from_template("""Answer the question based only on the following context:
            {context}
            
            Question: {question}
            """)
            
            # Create formatted prompt
            formatted_prompt = prompt.format(context=context, question=query)
            
            formatted_prompt = prompt.format(context=context, question=query)
            response = llm.invoke([HumanMessage(content=formatted_prompt)])

            st.subheader("Response:")
            st.write(response.content)
            
            
            top_source = docs[0].metadata.get("source", "Unknown")
            st.subheader("Final Answer Source:")
            st.write(top_source)
       
            
           

