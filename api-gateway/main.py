from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

CONTENT_SERVICE_URL = "http://localhost:5001"
RECOMMENDER_SERVICE_URL = "http://localhost:5002"

@app.get("/")
def home():
    return {"message": "API Gateway Running", "services": {
        "content": CONTENT_SERVICE_URL,
        "recommender": RECOMMENDER_SERVICE_URL
    }}

@app.get("/articles")
def get_articles():
    try:
        response = requests.get(f"{CONTENT_SERVICE_URL}/articles")
        return response.json()
    except Exception as e:
        return {"error": str(e)}

@app.get("/article/{article_id}")
def get_article(article_id: str):  # Changed to str
    try:
        response = requests.get(f"{CONTENT_SERVICE_URL}/article/{article_id}")
        return response.json()
    except Exception as e:
        return {"error": str(e)}

@app.get("/recommend")
def recommend(item_id: str):  # Changed to str
    try:
        response = requests.get(f"{RECOMMENDER_SERVICE_URL}/recommend?item_id={item_id}")
        return response.json()
    except Exception as e:
        return {"error": f"Recommender service error: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)