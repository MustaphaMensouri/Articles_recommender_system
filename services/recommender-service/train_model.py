import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import save_npz
import os

# Create models directory if it doesn't exist
os.makedirs('../../models', exist_ok=True)

# Load your CSV file
print("Loading data...")
df = pd.read_csv('../../data/df_500_000.csv')

# Keep ALL columns from original CSV
print(f"Original columns: {df.columns.tolist()}")

# Combine title + abstract for text analysis
df['text'] = df['title'].fillna('') + " " + df['abstract'].fillna('')
df = df.dropna(subset=['text']).reset_index(drop=True)

print(f"Data loaded: {len(df)} articles")

# Create TF-IDF vectorizer
print("Training TF-IDF model...")
tfidf = TfidfVectorizer(stop_words='english', max_features=50000)
tfidf_matrix = tfidf.fit_transform(df['text'])

print(f"TF-IDF matrix shape: {tfidf_matrix.shape}")

# Save models
print("Saving models...")
with open("../../models/tfidf_vectorizer.pkl", "wb") as f:
    pickle.dump(tfidf, f)

save_npz("../../models/tfidf_matrix.npz", tfidf_matrix)

# Save ALL original columns + text column
df.to_pickle("../../models/articles.pkl")

print("✅ Training complete! Models saved.")
print(f"Saved columns: {df.columns.tolist()}")