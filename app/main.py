from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Rule-Based Chatbot Backend")

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Rule-based chatbot backend is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}