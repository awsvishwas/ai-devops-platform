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
    
    try:
        client = genai.Client(api_key=api_key)
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=f"You are a Senior SRE. Briefly explain the root cause and fix for this error log:\n\n{req.log_snippet}",
        )
        return {"analysis": interaction.output_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
