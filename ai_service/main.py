from fastapi import FastAPI

app = FastAPI(
    title="KidVerse AI Service",
    description="AI-powered educational microservice",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to KidVerse AI Service"
    }


@app.get("/health")
def health_check():
    return {
        "project": "KidVerse AI",
        "service": "FastAPI AI Service",
        "status": "healthy",
        "version": "1.0.0"
    }