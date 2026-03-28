from fastapi import FastAPI, UploadFile, Depends
from sqlalchemy.orm import Session
from db import engine, SessionLocal
import models
from utils import extract_text, calculate_similarity
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/analyze")
async def analyze(file: UploadFile, db: Session = Depends(get_db)):
    text = extract_text(file)

    job_desc = "Looking for Python developer with React, SQL, FastAPI skills"

    score = calculate_similarity(text, job_desc)

    new_resume = models.Resume(filename=file.filename, score=score)
    db.add(new_resume)
    db.commit()

    return {
        "filename": file.filename,
        "score": score
    }

@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    resumes = db.query(models.Resume).all()
    return resumes
@app.post("/analyze")
async def analyze(file: UploadFile, db: Session = Depends(get_db)):
    
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are allowed"}

    try:
        text = extract_text(file)
    except Exception as e:
        return {"error": "Invalid or corrupted PDF file"}

    job_desc = "Looking for Python developer with React, SQL, FastAPI skills"

    score = calculate_similarity(text, job_desc)

    new_resume = models.Resume(filename=file.filename, score=score)
    db.add(new_resume)
    db.commit()

    return {
        "filename": file.filename,
        "score": score
    }