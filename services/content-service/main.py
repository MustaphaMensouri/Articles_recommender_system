from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load articles from pickle file
try:
    articles_df = pd.read_pickle("../../models/articles.pkl")
    print(f"✅ Loaded {len(articles_df)} articles")
    print(f"Article ID type: {type(articles_df.iloc[0]['id'])}")
    print(f"First article ID: {articles_df.iloc[0]['id']}")
except Exception as e:
    print(f"❌ Error loading articles: {e}")
    articles_df = pd.DataFrame()

@app.get("/")
def home():
    return {"message": "Content Service Running", "articles_count": len(articles_df)}

@app.get("/articles")
def get_articles():
    if articles_df.empty:
        return {"error": "No articles loaded", "articles": []}
    
    # Return first 50 articles for display
    articles = articles_df[['id', 'title', 'categories']].head(50).to_dict('records')
    return {"articles": articles}

@app.get("/article/{article_id}")
def get_article(article_id: str):
    if articles_df.empty:
        return {"error": "No articles loaded"}
    
    print(f"Fetching article: {article_id}")
    
    # Try to convert to float for comparison
    try:
        article_id_float = float(article_id)
        article = articles_df[articles_df['id'] == article_id_float]
    except:
        return {"error": f"Invalid article ID: {article_id}"}
    
    if len(article) > 0:
        article_dict = article.iloc[0].to_dict()
        # Convert any NaN values to None for JSON serialization
        article_dict = {k: (None if pd.isna(v) else v) for k, v in article_dict.items()}
        print(f"✅ Article found")
        return article_dict
    
    print(f"❌ Article not found")
    return {"error": "Article not found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5001)