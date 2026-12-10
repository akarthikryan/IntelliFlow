
from fastapi import FastAPI

app = FastAPI(
    title="IntelliFlow API",
    description="AI-Powered Enterprise Workflow Management Platform",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to IntelliFlow API",
        "status": "running"
    }


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "application": "IntelliFlow",
        "version": "1.0.0"
    }
