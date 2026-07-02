import os
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Cache the dataset and similarity matrix to avoid recalculating on every user action
_movies_df = None
_similarity_matrix = None

def load_data():
    """
    Loads the preprocessed movie dataset and calculates the cosine similarity matrix.
    Uses caching to ensure this expensive operation is performed only once.
    """
    global _movies_df, _similarity_matrix
    if _movies_df is not None:
        return _movies_df, _similarity_matrix
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    pkl_path = os.path.join(current_dir, "dataset", "movies.pkl")
    
    if not os.path.exists(pkl_path):
        raise FileNotFoundError(
            f"Preprocessed dataset not found at {pkl_path}. "
            f"Please run the download_and_preprocess.py script first."
        )
        
    # Load dataset
    _movies_df = pd.read_pickle(pkl_path)
    
    # Vectorize the 'tags' column
    # We use CountVectorizer with 5000 max features and English stop words
    cv = CountVectorizer(max_features=5000, stop_words='english')
    vector = cv.fit_transform(_movies_df['tags']).toarray()
    
    # Calculate cosine similarity matrix
    _similarity_matrix = cosine_similarity(vector)
    
    return _movies_df, _similarity_matrix

def recommend_movies(movie_title, top_n=10):
    """
    Given a movie title, finds and returns the top N similar movies.
    
    Parameters:
    - movie_title (str): Title of the movie to base recommendations on.
    - top_n (int): Number of recommendations to return (default 10).
    
    Returns:
    - list of dicts: Recommendations with movie_id, title, overview, genres, and vote_average.
    """
    df, similarity = load_data()
    
    # Find the index of the movie that matches the title
    matched_indices = df[df['title'].str.lower() == movie_title.lower()].index
    
    if len(matched_indices) == 0:
        # Fallback to case-insensitive partial match if exact match fails
        matched_indices = df[df['title'].str.lower().str.contains(movie_title.lower())].index
        if len(matched_indices) == 0:
            return []
            
    movie_idx = matched_indices[0]
    
    # Get similarity scores for this movie
    similarity_scores = similarity[movie_idx]
    
    # Sort scores in descending order and select top_n (skipping the first item which is the movie itself)
    similar_movies_indices = sorted(
        list(enumerate(similarity_scores)), 
        key=lambda x: x[1], 
        reverse=True
    )[1:top_n + 1]
    
    recommendations = []
    for score_tuple in similar_movies_indices:
        idx = score_tuple[0]
        row = df.iloc[idx]
        
        recommendations.append({
            'movie_id': int(row['movie_id']),
            'title': str(row['title']),
            'overview': str(row['overview']),
            'genres': list(row['genres']),
            'vote_average': float(row['vote_average']),
            'similarity_score': float(score_tuple[1])
        })
        
    return recommendations
