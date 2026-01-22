# backend/qa_utils.py
import os
import shutil
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.chains.retrieval_qa.base import RetrievalQA
from dotenv import load_dotenv

load_dotenv()

def load_pdf(file_path):
    loader = PyPDFLoader(file_path)
    return loader.load()

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    return splitter.split_documents(documents)

def create_vector_store(chunks):
    embeddings = OpenAIEmbeddings()
    return FAISS.from_documents(chunks, embeddings)

def build_qa_chain(vector_store):
    retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 3})
    llm = ChatOpenAI()
    return RetrievalQA.from_chain_type(llm=llm, retriever=retriever)

def answer_question(qa_chain, question):
    return qa_chain.invoke(question)

def summarize_pdf(qa_chain):
    prompt = "You are a helpful assistant. Summarize all the pdf text in 10 lines."
    return qa_chain.invoke(prompt)

def clear_vectorstore(vector_store_path="backend/faiss_index"):
    if os.path.exists(vector_store_path):
        shutil.rmtree(vector_store_path)
