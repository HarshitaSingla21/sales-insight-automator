from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from dotenv import load_dotenv
import os

load_dotenv()

import pandas as pd
from llm import generate_summary
from email_service import send_email

app = FastAPI(
    title="Sales Insight Automator API",
    version="1.0"
)

@app.get("/")
def root():
    return {"message": "Sales Insight Automator running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    email: str = Form(...)
):

    # Validate file type
    if not file.filename.endswith((".csv", ".xlsx")):
        raise HTTPException(status_code=400, detail="Invalid file type")

    try:
        # Read dataset
        if file.filename.endswith(".csv"):
            df = pd.read_csv(file.file)
        else:
            df = pd.read_excel(file.file)

        # Generate AI summary
        summary = generate_summary(df)

        # Send email
        send_email(email, summary)

        return {"message": "Summary generated and sent successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
