
from fastapi import FastAPI

app = FastAPI(title="Secure Job Portal")

jobs = [
    {"id": 1, "title": "Python Developer"},
    {"id": 2, "title": "DevOps Engineer"},
    {"id": 3, "title": "ML Engineer"}
]

@app.get("/")
def home():
    return {"message": "Welcome to Secure Job Portal"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/jobs")
def get_jobs():
    return {"jobs": jobs}
