from fastapi import FastAPI
from app.api.routes import router

app=FastAPI(
    title="Semantic Cache Engine",
    description="A semantic caching system for reducing unnecessary LLM API call.",
    version="1.0.0"
)
app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "Semantic Cache Engine is running!",
        "status": "success"
    }