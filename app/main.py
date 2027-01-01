import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai

app = FastAPI(title="AI DevOps Log Analyzer")

class LogRequest(BaseModel):
    log_snippet: str

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/analyze")
def analyze_log(req: LogRequest):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY not set")
    
    client = genai.Client(api_key=api_key)
    prompt = f"You are a Senior SRE. Briefly explain the root cause and fix for this error log:\n\n{req.log_snippet}"
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return {"analysis": response.text}
