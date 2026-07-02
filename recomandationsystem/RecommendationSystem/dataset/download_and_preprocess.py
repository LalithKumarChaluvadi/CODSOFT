import os
import urllib.request
import ast
import pandas as pd
import nltk
from nltk.stem.porter import PorterStemmer

# Ensure NLTK resources are available if needed, but we can do a simple stemming implementation
# or import NLTK. Since NLTK is in requirements.txt, we can use it.

MOVIES_URL = "https://huggingface.co/datasets/PandaBear900/cineai-tmdb/resolve/main/tmdb_5000_movies.csv"
CREDITS_URL = "https://huggingface.co/datasets/PandaBear900/cineai-tmdb/resolve/main/tmdb_5000_credits.csv"


def download_file(url, filename):
    print(f"Downloading {url} to {filename}...")
    # Using urllib.request.urlretrieve with a simple progress reporter
    def report(block_num, block_size, total_size):
        read_so_far = block_num * block_size
        if total_size > 0:
            percent = read_so_far * 1e2 / total_size
            print(f"\rProgress: {percent:.1f}% ({read_so_far / (1024*1024):.2f} MB of {total_size / (1024*1024):.2f} MB)", end="")
        else:
            print(f"\rDownloaded {read_so_far / (1024*1024):.2f} MB", end="")
    
    urllib.request.urlretrieve(url, filename, reporthook=report)
    print("\nDownload complete.")

def parse_json_list(json_str, key_name='name'):
    if not isinstance(json_str, str) or pd.isna(json_str):
        return []
    try:
        items = ast.literal_eval(json_str)
        return [item[key_name] for item in items if key_name in item]
    except (ValueError, SyntaxError):
        return []

def parse_cast(cast_str, max_actors=3):
    if not isinstance(cast_str, str) or pd.isna(cast_str):
        return []
    try:
        cast_list = ast.literal_eval(cast_str)
        return [actor['name'] for actor in cast_list[:max_actors] if 'name' in actor]
    except (ValueError, SyntaxError):
        return []

def parse_director(crew_str):
    if not isinstance(crew_str, str) or pd.isna(crew_str):
        return []
    try:
        crew_list = ast.literal_eval(crew_str)
        for member in crew_list:
            if member.get('job') == 'Director':
                return [member['name']]
        return []
    except (ValueError, SyntaxError):
        return []

def preprocess_data(dataset_dir):
    movies_path = os.path.join(dataset_dir, "tmdb_5000_movies.csv")
    credits_path = os.path.join(dataset_dir, "tmdb_5000_credits.csv")
    
    if not os.path.exists(movies_path):
        download_file(MOVIES_URL, movies_path)
    else:
        print("tmdb_5000_movies.csv already exists.")
        
    if not os.path.exists(credits_path):
        download_file(CREDITS_URL, credits_path)
    else:
        print("tmdb_5000_credits.csv already exists.")

    print("Loading datasets...")
    movies = pd.read_csv(movies_path)
    credits = pd.read_csv(credits_path)
    
    print(f"Movies shape: {movies.shape}, Credits shape: {credits.shape}")
    
    # Merge datasets on title
    print("Merging datasets...")
    # credits has movie_id, title, cast, crew
    # movies has budget, genres, homepage, id, keywords, original_language, original_title, overview, popularity, production_companies, production_countries, release_date, revenue, runtime, spoken_languages, status, tagline, title, vote_average, vote_count
    # Merge on title
    movies = movies.merge(credits, on='title')
    
    # We want to keep: movie_id (from credits), title, overview, genres, keywords, cast, crew, vote_average
    cols_to_keep = ['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew', 'vote_average']

    movies = movies[cols_to_keep]
    
    print("Cleaning and parsing columns...")
    # Drop rows with empty overview or title
    movies.dropna(subset=['overview', 'title'], inplace=True)
    
    # Parse json lists
    movies['genres_list'] = movies['genres'].apply(lambda x: parse_json_list(x))
    movies['keywords_list'] = movies['keywords'].apply(lambda x: parse_json_list(x))
    movies['cast_list'] = movies['cast'].apply(lambda x: parse_cast(x))
    movies['director_list'] = movies['crew'].apply(lambda x: parse_director(x))
    
    # Collapse spaces for tags column to ensure "Johnny Depp" is treated as "JohnnyDepp"
    def collapse_spaces(lst):
        return [item.replace(" ", "") for item in lst]
    
    movies['genres_clean'] = movies['genres_list'].apply(collapse_spaces)
    movies['keywords_clean'] = movies['keywords_list'].apply(collapse_spaces)
    movies['cast_clean'] = movies['cast_list'].apply(collapse_spaces)
    movies['director_clean'] = movies['director_list'].apply(collapse_spaces)
    
    # Split overview into word tokens
    movies['overview_tokens'] = movies['overview'].apply(lambda x: x.split())
    
    # Combine into tags
    print("Creating combined tags...")
    movies['tags_list'] = (
        movies['overview_tokens'] + 
        movies['genres_clean'] + 
        movies['keywords_clean'] + 
        movies['cast_clean'] + 
        movies['director_clean']
    )
    
    # Stemming
    print("Stemming tags...")
    ps = PorterStemmer()
    def stem_tokens(tokens):
        return [ps.stem(token.lower()) for token in tokens]
    
    movies['tags_stemmed'] = movies['tags_list'].apply(stem_tokens)
    movies['tags'] = movies['tags_stemmed'].apply(lambda x: " ".join(x))
    
    # Final dataframe for application
    # We will keep: movie_id, title, overview, genres_list (as genres), vote_average, tags
    final_df = movies[['movie_id', 'title', 'overview', 'genres_list', 'vote_average', 'tags']].copy()
    final_df.rename(columns={'genres_list': 'genres'}, inplace=True)
    
    output_path = os.path.join(dataset_dir, "movies.pkl")
    print(f"Saving preprocessed dataframe to {output_path}...")
    final_df.to_pickle(output_path)
    print("Preprocessing completed successfully.")

if __name__ == "__main__":
    dataset_dir = os.path.dirname(os.path.abspath(__file__))
    preprocess_data(dataset_dir)
