import os
import streamlit as st
import pandas as pd
import requests
import urllib.parse

# Set Page Config
st.set_page_config(
    page_title="CineMatch - Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium Styling Injection
st.markdown("""
<style>
/* Custom fonts */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
}

/* App Header Styling */
.title-container {
    text-align: center;
    padding: 1.5rem 0;
    margin-bottom: 1.5rem;
    background: radial-gradient(circle at 50% 50%, rgba(255, 75, 75, 0.1) 0%, transparent 60%);
}

.title-text {
    font-size: 3.5rem;
    font-weight: 800;
    margin: 0;
    background: linear-gradient(135deg, #FF4B4B 0%, #FF8F00 50%, #9C27B0 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle-text {
    font-size: 1.1rem;
    color: #a0aec0;
    margin-top: 0.5rem;
    font-weight: 300;
}

/* Movie Details Section */
.hero-movie-container {
    background: linear-gradient(135deg, rgba(26, 32, 44, 0.8) 0%, rgba(45, 55, 72, 0.4) 100%);
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    padding: 1.5rem;
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
    backdrop-filter: blur(8px);
}

.movie-title-header {
    font-size: 2.2rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 0.5rem;
}

.movie-meta-badge {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 0.85rem;
    color: #e2e8f0;
    margin-right: 8px;
    display: inline-block;
    margin-bottom: 8px;
}

.movie-genre-badge {
    background: rgba(255, 75, 75, 0.15);
    border: 1px solid rgba(255, 75, 75, 0.3);
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 0.85rem;
    color: #FF4B4B;
    margin-right: 8px;
    display: inline-block;
    font-weight: 500;
    margin-bottom: 8px;
}

.movie-rating-badge {
    background: rgba(255, 215, 0, 0.15);
    border: 1px solid rgba(255, 215, 0, 0.30);
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 0.85rem;
    color: #FFD700;
    margin-right: 8px;
    display: inline-block;
    font-weight: 600;
    margin-bottom: 8px;
}

/* Movie Recommendations Grid */
.recommendations-header {
    font-size: 1.8rem;
    font-weight: 700;
    margin-top: 1rem;
    margin-bottom: 1.5rem;
    border-left: 5px solid #FF4B4B;
    padding-left: 15px;
    color: #ffffff;
}

/* Movie cards styling */
.movie-card-container {
    border-radius: 12px;
    background: rgba(26, 32, 44, 0.5);
    border: 1px solid rgba(255, 255, 255, 0.08);
    padding: 12px;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    margin-bottom: 10px;
    text-align: center;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}

.movie-card-container:hover {
    transform: translateY(-8px);
    border-color: rgba(255, 75, 75, 0.5);
    box-shadow: 0 12px 20px rgba(0, 0, 0, 0.3);
    background: rgba(26, 32, 44, 0.8);
}

.movie-poster-img {
    border-radius: 8px;
    width: 100%;
    aspect-ratio: 2/3;
    object-fit: cover;
    margin-bottom: 8px;
    box-shadow: 0 4px 8px rgba(0,0,0,0.2);
}

.movie-card-title {
    font-size: 0.95rem;
    font-weight: 600;
    margin-top: 8px;
    margin-bottom: 4px;
    color: #FFFFFF;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.movie-card-rating {
    color: #FFD700;
    font-weight: 600;
    font-size: 0.85rem;
    display: inline-block;
    margin-bottom: 4px;
}

.movie-card-genre {
    font-size: 0.75rem;
    background: rgba(255, 255, 255, 0.05);
    color: #a0aec0;
    border-radius: 4px;
    padding: 1px 6px;
    display: inline-block;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-width: 95%;
}
</style>
""", unsafe_allow_html=True)

# Helper: Generate custom SVG placeholder poster
def get_placeholder_poster(title):
    svg = f"""<svg xmlns='http://www.w3.org/2000/svg' width='500' height='750' viewBox='0 0 500 750'>
        <rect width='500' height='750' fill='#121824'/>
        <defs>
            <linearGradient id='grad' x1='0%' y1='0%' x2='100%' y2='100%'>
                <stop offset='0%' style='stop-color:#FF4B4B;stop-opacity:1' />
                <stop offset='100%' style='stop-color:#3b0066;stop-opacity:1' />
            </linearGradient>
        </defs>
        <rect x='20' y='20' width='460' height='710' rx='15' fill='url(#grad)' opacity='0.15' stroke='url(#grad)' stroke-width='3'/>
        <text x='50%' y='40%' dominant-baseline='middle' text-anchor='middle' font-family='sans-serif' font-size='26' font-weight='bold' fill='#FF4B4B'>🎬 CineMatch</text>
        <text x='50%' y='55%' dominant-baseline='middle' text-anchor='middle' font-family='sans-serif' font-size='20' font-weight='600' fill='#ffffff'>{title}</text>
        <text x='50%' y='85%' dominant-baseline='middle' text-anchor='middle' font-family='sans-serif' font-size='14' fill='#8a99ad'>Poster Not Available</text>
    </svg>"""
    encoded_svg = urllib.parse.quote(svg)
    return f"data:image/svg+xml;utf8,{encoded_svg}"

# Helper: Fetch poster from TMDB API with cache
@st.cache_data(show_spinner=False)
def fetch_movie_poster(movie_id, title, api_key):
    if not api_key:
        return get_placeholder_poster(title)
    
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    try:
        response = requests.get(url, timeout=3.0)
        if response.status_code == 200:
            data = response.json()
            poster_path = data.get('poster_path')
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500/{poster_path}"
        # Fallback to placeholder if response is invalid or missing path
        return get_placeholder_poster(title)
    except Exception:
        # Fallback on connection errors / timeouts
        return get_placeholder_poster(title)

# Sidebar setup
st.sidebar.markdown("<h2 style='text-align: center;'>🎬 CineMatch Settings</h2>", unsafe_allow_html=True)
st.sidebar.write("Configure the system parameters below.")

# TMDB API Key Section
api_key = st.sidebar.text_input(
    "TMDB API Key (Optional)",
    value="8265bd1679663a7ea12ac168da84d2e8",  # Demo key
    type="password",
    help="Enter your TMDB API v3 key. A working demonstration key is provided. Clear this field to use offline SVG poster generation."
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
### 🧠 How It Works
CineMatch analyzes metadata for 5,000+ films from the **TMDb Movie Database**.
1. **Feature Engineering**: Standardizes genres, keywords, cast (top 3 actors), director, and overviews.
2. **Text Representation**: Stemming is applied using NLTK's `PorterStemmer` to reduce words to their root forms, then vectorized using a `CountVectorizer`.
3. **Similarity Metric**: Computes **Cosine Similarity** between the target movie's vector and all other movies in the corpus to identify the closest matches.
""")

st.sidebar.markdown("---")
st.sidebar.info("developed with 💖 using Streamlit, Pandas, Scikit-Learn & NLTK.")

# Try importing the recommender engine
try:
    from recommend import recommend_movies, load_data
    movies_df, _ = load_data()
    data_loaded = True
except Exception as e:
    data_loaded = False
    error_msg = str(e)

# Main Application logic
if not data_loaded:
    st.markdown("<div class='title-container'><h1 class='title-text'>🎬 CineMatch</h1><p class='subtitle-text'>A Premium Content-Based Movie Recommender</p></div>", unsafe_allow_html=True)
    st.warning("⚠️ Preprocessed dataset `movies.pkl` not found.")
    st.write("We need to download the TMDB 5000 movies dataset and preprocess it to extract features, build tag vocabularies, and compile the model data.")
    
    if st.button("🚀 Download & Preprocess TMDB Dataset Now (~30 seconds)"):
        with st.spinner("Downloading raw datasets (~45MB total) and cleaning data..."):
            try:
                from dataset.download_and_preprocess import preprocess_data
                dataset_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dataset")
                preprocess_data(dataset_dir)
                st.success("Dataset successfully processed!")
                st.rerun()
            except Exception as err:
                st.error(f"Error during preprocessing: {err}")
    st.stop()

# Header Banner
st.markdown("""
<div class='title-container'>
    <h1 class='title-text'>🎬 CINEMATCH</h1>
    <p class='subtitle-text'>Discover your next favorite movie using AI-powered Content-Based Filtering</p>
</div>
""", unsafe_allow_html=True)

# Movie Selection Section
st.write("### 🔍 Select a Movie")

# Initialize session state value if not present
if "selected_movie_title_key" not in st.session_state:
    st.session_state.selected_movie_title_key = movies_df['title'].values[0]

# Find index of the default title
default_index = 0
try:
    default_index = list(movies_df['title'].values).index(st.session_state.selected_movie_title_key)
except ValueError:
    pass

selected_movie_title = st.selectbox(
    "Type or select a movie from the dropdown:",
    movies_df['title'].values,
    index=default_index,
    key="movie_selectbox"
)

# Update state if changed manually
if selected_movie_title != st.session_state.selected_movie_title_key:
    st.session_state.selected_movie_title_key = selected_movie_title


# Initialize Session State for Selected Recommendation Details
if "selected_details" not in st.session_state:
    st.session_state.selected_details = None

# If a movie is selected, show details
if selected_movie_title:
    movie_row = movies_df[movies_df['title'] == selected_movie_title].iloc[0]
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        # Load Selected Movie Poster
        with st.spinner("Loading poster..."):
            poster_url = fetch_movie_poster(movie_row['movie_id'], movie_row['title'], api_key)
        st.image(poster_url, use_column_width=True)
        
    with col2:
        st.markdown(f"<div class='movie-title-header'>{movie_row['title']}</div>", unsafe_allow_html=True)
        
        # Badges
        st.markdown(f"""
        <span class='movie-rating-badge'>⭐ {movie_row['vote_average']:.1f}/10</span>
        """, unsafe_allow_html=True)
        
        for g in movie_row['genres']:
            st.markdown(f"<span class='movie-genre-badge'>{g}</span>", unsafe_allow_html=True)
            
        st.markdown(f"<span class='movie-meta-badge'>ID: {movie_row['movie_id']}</span>", unsafe_allow_html=True)
        
        st.write("#### 📝 Overview")
        st.write(movie_row['overview'])
        
        # Recommendations Button
        if st.button("🎯 Recommend Similar Movies", type="primary", use_container_width=True):
            st.session_state.selected_details = None # Clear detail view on new search
            with st.spinner("Finding similar movies..."):
                recommendations = recommend_movies(selected_movie_title, top_n=10)
                if recommendations:
                    st.session_state.current_recommendations = recommendations
                else:
                    st.error("No recommendations found.")
                    st.session_state.current_recommendations = []

# Show Recommendations if available
if "current_recommendations" in st.session_state and st.session_state.current_recommendations:
    st.markdown("<div class='recommendations-header'>🍿 Top 10 Recommended Movies</div>", unsafe_allow_html=True)
    
    recs = st.session_state.current_recommendations
    
    # We display them in two rows of 5 columns
    # Row 1
    row1_cols = st.columns(5)
    for idx in range(5):
        if idx < len(recs):
            movie = recs[idx]
            with row1_cols[idx]:
                rec_poster = fetch_movie_poster(movie['movie_id'], movie['title'], api_key)
                
                # Render beautiful custom card
                primary_genre = movie['genres'][0] if movie['genres'] else "Movie"
                st.markdown(f"""
                <div class="movie-card-container">
                    <img class="movie-poster-img" src="{rec_poster}" />
                    <div class="movie-card-title" title="{movie['title']}">{movie['title']}</div>
                    <div class="movie-card-rating">⭐ {movie['vote_average']:.1f}/10</div><br/>
                    <div class="movie-card-genre">{primary_genre}</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Render details button
                if st.button("View Info", key=f"rec_btn_{movie['movie_id']}", use_container_width=True):
                    st.session_state.selected_details = movie
                    
    # Row 2
    row2_cols = st.columns(5)
    for idx in range(5, 10):
        if idx < len(recs):
            movie = recs[idx]
            with row2_cols[idx - 5]:
                rec_poster = fetch_movie_poster(movie['movie_id'], movie['title'], api_key)
                
                # Render beautiful custom card
                primary_genre = movie['genres'][0] if movie['genres'] else "Movie"
                st.markdown(f"""
                <div class="movie-card-container">
                    <img class="movie-poster-img" src="{rec_poster}" />
                    <div class="movie-card-title" title="{movie['title']}">{movie['title']}</div>
                    <div class="movie-card-rating">⭐ {movie['vote_average']:.1f}/10</div><br/>
                    <div class="movie-card-genre">{primary_genre}</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Render details button
                if st.button("View Info", key=f"rec_btn_{movie['movie_id']}", use_container_width=True):
                    st.session_state.selected_details = movie

# Show detail sheet at the bottom if a recommendation is clicked
if st.session_state.selected_details:
    detail_movie = st.session_state.selected_details
    st.markdown("---")
    st.markdown(f"<div class='recommendations-header'>ℹ️ About '{detail_movie['title']}'</div>", unsafe_allow_html=True)
    
    d_col1, d_col2 = st.columns([1, 4])
    
    with d_col1:
        d_poster = fetch_movie_poster(detail_movie['movie_id'], detail_movie['title'], api_key)
        st.image(d_poster, use_column_width=True)
        
    with d_col2:
        st.markdown(f"### {detail_movie['title']}")
        
        # Meta info
        st.markdown(f"""
        <span class='movie-rating-badge'>⭐ {detail_movie['vote_average']:.1f}/10</span>
        <span class='movie-meta-badge'>Similarity Score: {detail_movie['similarity_score'] * 100:.1f}%</span>
        """, unsafe_allow_html=True)
        
        # Genres
        for g in detail_movie['genres']:
            st.markdown(f"<span class='movie-genre-badge'>{g}</span>", unsafe_allow_html=True)
            
        st.write("#### 📝 Overview")
        st.write(detail_movie['overview'])
        
        # Button to set this movie as the main query
        if st.button(f"🔍 Make '{detail_movie['title']}' the Active Search", use_container_width=True):
            # Find title index
            matching_idx = movies_df[movies_df['title'] == detail_movie['title']].index
            if len(matching_idx) > 0:
                # We can set selected movie title in selectbox. Streamlit will use selectbox value.
                # To set selectbox default value programmatically in Streamlit, we must set it using query params or session state key.
                # Let's write the active search to session state and rerun.
                # In Streamlit, selectbox has a `key` parameter. Let's make selectbox use a session state key!
                st.session_state.selected_movie_title_key = detail_movie['title']
                st.session_state.selected_details = None
                st.session_state.current_recommendations = recommend_movies(detail_movie['title'], top_n=10)
                st.rerun()
