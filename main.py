# backend/main.py
import os
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from qa_utils import *

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "backend/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)



@app.post("/upload/")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    documents = load_pdf(file_path)
    chunks = split_documents(documents)
    vector_store = create_vector_store(chunks)
    global qa_chain
    qa_chain = build_qa_chain(vector_store)

    return {"message": "PDF processed and vector store created."}

@app.post("/ask/")
async def ask_question(question: str = Form(...)):
    if not qa_chain:
        return JSONResponse(content={"error": "Vector store not initialized."}, status_code=400)
    response = answer_question(qa_chain, question)
    return {"answer": response["result"]}

@app.get("/summarize/")
async def get_summary():
    if not qa_chain:
        return JSONResponse(content={"error": "Vector store not initialized."}, status_code=400)
    summary = summarize_pdf(qa_chain)
    return {"summary": summary["result"]}
# backend/main.py

@app.get("/clear/")
async def clear_store():
    success = clear_vectorstore()
    if success:
        return {"message": "Vector store cleared."}
    else:
        return {"message": "No vector store found."}
