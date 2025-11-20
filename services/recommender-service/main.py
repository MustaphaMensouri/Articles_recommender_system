from fastapi import FastAPI
import pickle
from scipy.sparse import load_npz
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

app = FastAPI()

# Load models on startup
tfidf_matrix = None
articles_df = None

@app.on_event("startup")
def load_models():
    global tfidf_matrix, articles_df
    print("Loading models...")
    tfidf_matrix = load_npz("../../models/tfidf_matrix.npz")
    articles_df = pd.read_pickle("../../models/articles.pkl")
    print("✅ Models loaded!")

@app.get("/recommend")
def recommend(item_id: str, top_n: int = 5):
    # Find article index
    article_idx = articles_df[articles_df['id'] == float(item_id)].index
    
    if len(article_idx) == 0:

        return {"error": f"Article with id {item_id} not found"}
        
    
    idx = article_idx[0]
    
    # Calculate cosine similarity
    cosine_sim = cosine_similarity(tfidf_matrix[idx], tfidf_matrix).flatten()
    
    # Get top N similar articles (excluding itself)
    similar_indices = cosine_sim.argsort()[::-1][1:top_n+1]
    
    # Get article IDs and scores
    recommendations = []
    for sim_idx in similar_indices:
        recommendations.append({
            "id": articles_df.iloc[sim_idx]['id'],
            "title": articles_df.iloc[sim_idx]['title'],
            "similarity": float(cosine_sim[sim_idx])
        })
    
    return {
        "item_id": item_id,
        "recommendations": recommendations
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5002)