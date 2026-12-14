from fastapi import FastAPI

app = FastAPI(
    title="Shalem Holdings Task API",
    description="A simple Task Management API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health():
    return {"status": "ok"}
