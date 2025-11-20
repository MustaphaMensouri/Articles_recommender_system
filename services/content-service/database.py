import sqlite3

DB_PATH = "../../data/articles.db"

def init_db():
    """Create database and add sample data"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY,
            title TEXT,
            content TEXT,
            category TEXT
        )
    ''')
    
    # Add sample data if empty
    cursor.execute("SELECT COUNT(*) FROM articles")
    if cursor.fetchone()[0] == 0:
        sample_articles = [
            (1, "Python Basics", "Learn Python programming fundamentals variables loops functions", "Programming"),
            (2, "Machine Learning Intro", "Introduction to machine learning algorithms and neural networks", "AI"),
            (3, "Web Development", "HTML CSS JavaScript for building modern websites", "Web"),
            (4, "Data Science Guide", "Python pandas numpy for data analysis and visualization", "Data"),
            (5, "Deep Learning", "Neural networks deep learning tensorflow keras pytorch", "AI"),
        ]
        cursor.executemany("INSERT INTO articles VALUES (?, ?, ?, ?)", sample_articles)
    
    conn.commit()
    conn.close()

def get_all_articles():
    """Get all articles"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, category FROM articles")
    articles = [{"id": row[0], "title": row[1], "category": row[2]} for row in cursor.fetchall()]
    conn.close()
    return articles

def get_article_by_id(article_id):
    """Get single article by ID"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM articles WHERE id = ?", (article_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return {"id": row[0], "title": row[1], "content": row[2], "category": row[3]}
    return None