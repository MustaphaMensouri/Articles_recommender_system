const API_URL = 'http://localhost:5000';

window.onload = function() {
    loadArticles();
};

async function loadArticles() {
    try {
        const response = await fetch(`${API_URL}/articles`);
        const data = await response.json();
        
        const articlesList = document.getElementById('articles-list');
        articlesList.innerHTML = '';
        
        if (data.error) {
            articlesList.innerHTML = '<p style="color: red;">Error: ' + data.error + '</p>';
            return;
        }
        
        data.articles.forEach(article => {
            const card = document.createElement('div');
            card.className = 'article-card';
            // Store article ID properly
            card.setAttribute('data-article-id', article.id);
            card.onclick = () => viewArticle(article.id);
            card.innerHTML = `
                <div class="article-title">${article.title}</div>
                <div class="article-id">ID: ${article.id}</div>
                <div class="article-category">Categories: ${article.categories}</div>
            `;
            articlesList.appendChild(card);
        });
    } catch (error) {
        console.error('Error loading articles:', error);
        document.getElementById('articles-list').innerHTML = 
            '<p style="color: red;">Error loading articles. Make sure Content Service is running on port 5001</p>';
    }
}

async function viewArticle(articleId) {
    console.log('Viewing article:', articleId);
    
    try {
        const response = await fetch(`${API_URL}/article/${articleId}`);
        const article = await response.json();
        
        console.log('Article data:', article);
        
        if (article.error) {
            alert('Article not found: ' + article.error);
            return;
        }
        
        // Show article details section
        document.getElementById('article-details-section').style.display = 'block';
        
        // Display all article information
        const detailsDiv = document.getElementById('article-details');
        detailsDiv.innerHTML = `
            <div class="detail-box">
                <div class="detail-title">${article.title}</div>
                
                <div class="detail-info">
                    <span class="detail-label">ID:</span> ${article.id}
                </div>
                
                ${article.authors ? `
                <div class="detail-info">
                    <span class="detail-label">Authors:</span> ${article.authors}
                </div>
                ` : ''}
                
                <div class="detail-info">
                    <span class="detail-label">Categories:</span> ${article.categories}
                </div>
                
                ${article.submitter ? `
                <div class="detail-info">
                    <span class="detail-label">Submitter:</span> ${article.submitter}
                </div>
                ` : ''}
                
                ${article.comments ? `
                <div class="detail-info">
                    <span class="detail-label">Comments:</span> ${article.comments}
                </div>
                ` : ''}
                
                ${article['journal-ref'] ? `
                <div class="detail-info">
                    <span class="detail-label">Journal Reference:</span> ${article['journal-ref']}
                </div>
                ` : ''}
                
                ${article.doi ? `
                <div class="detail-info">
                    <span class="detail-label">DOI:</span> ${article.doi}
                </div>
                ` : ''}
                
                <div class="detail-info">
                    <span class="detail-label">Abstract:</span>
                    <div class="abstract-text">${article.abstract}</div>
                </div>
                
                <button onclick="getRecommendations('${article.id}')">Get Similar Articles</button>
            </div>
        `;
        
        // Scroll to article details
        document.getElementById('article-details-section').scrollIntoView({ behavior: 'smooth' });
        
    } catch (error) {
        console.error('Error viewing article:', error);
        alert('Error loading article details: ' + error.message);
    }
}

function closeArticle() {
    document.getElementById('article-details-section').style.display = 'none';
    document.getElementById('recommendations').innerHTML = '';
}

async function getRecommendations(itemId) {
    console.log('Getting recommendations for:', itemId);
    
    if (!itemId || itemId === 'undefined') {
        alert('Invalid article ID');
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/recommend?item_id=${itemId}`);
        const data = await response.json();
        
        console.log('Recommendations data:', data);
        
        if (data.error) {
            alert('Error getting recommendations: ' + data.error);
            return;
        }
        
        const recommendationsDiv = document.getElementById('recommendations');
        recommendationsDiv.innerHTML = '<h3>Similar Articles:</h3>';
        
        if (!data.recommendations || data.recommendations.length === 0) {
            recommendationsDiv.innerHTML += '<p>No recommendations found</p>';
            return;
        }
        
        data.recommendations.forEach(rec => {
            const card = document.createElement('div');
            card.className = 'article-card';
            card.onclick = () => viewArticle(rec.id);
            card.innerHTML = `
                <div class="article-title">${rec.title}</div>
                <div class="article-id">ID: ${rec.id}</div>
                <div class="score">Similarity: ${(rec.similarity * 100).toFixed(1)}%</div>
            `;
            recommendationsDiv.appendChild(card);
        });
        
        // Scroll to recommendations
        recommendationsDiv.scrollIntoView({ behavior: 'smooth' });
        
    } catch (error) {
        console.error('Error getting recommendations:', error);
        alert('Error loading recommendations. Make sure Recommender Service is running on port 5002. Error: ' + error.message);
    }
}