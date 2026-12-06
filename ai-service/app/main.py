
from fastapi import FastAPI

app = FastAPI(
    title="DISHA AI Service",
    description="AI and NLP services for interview preparation",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DISHA AI Service",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "service": "DISHA AI Service",
        "status": "Healthy"
    }

