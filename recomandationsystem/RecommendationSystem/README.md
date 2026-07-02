# 🎬 CineMatch - Movie Recommendation System

CineMatch is a premium, AI-powered movie recommendation system built with Python, Streamlit, Scikit-Learn, and Pandas. It uses **Content-Based Filtering** with **Natural Language Processing (NLP)** and **Cosine Similarity** to suggest movies based on user preferences.

## ✨ Features

- **Search / Select Movies**: Search from a database of over 4,800 movies using an interactive, autocomplete dropdown.
- **Top 10 Similar Movies**: Recommends the 10 most relevant movies with their corresponding similarity scores.
- **Detailed Information**: Expands details for selected recommendations showing movie overview, rating, and genres.
- **Vibrant UI**: Sleek dark mode interface styled with premium CSS fonts, gradients, hover micro-animations, and glassmorphism.
- **Dynamic Poster Display**: Fetches movie posters in real-time from the TMDb API with an offline-friendly SVG card fallback for missing posters.
- **Smart Setup**: Run dataset downloading and cleaning directly from the Streamlit UI or the terminal.

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Data Manipulation**: Pandas, NumPy
- **Machine Learning**: Scikit-Learn (CountVectorizer, Cosine Similarity)
- **Natural Language Processing**: NLTK (PorterStemmer)
- **HTTP Client**: Requests

---

## 📁 Project Structure

```text
RecommendationSystem/
│
├── dataset/
│   ├── download_and_preprocess.py  # Python script to download raw data & generate pickles
│   ├── tmdb_5000_movies.csv        # Downloaded TMDB movies file (approx 5.7MB)
│   ├── tmdb_5000_credits.csv       # Downloaded TMDB credits file (approx 40MB)
│   └── movies.pkl                  # Serialized cleaned dataframe for the app (~3MB)
│
├── app.py                         # Main Streamlit web application & UI components
├── recommend.py                   # Recommendation engine & similarity calculations
├── requirements.txt               # Required Python packages
└── README.md                      # Project setup & usage guide
```

---

## 🚀 Installation & Running

Follow these steps to run the application locally:

### 1. Prerequisites
Make sure you have **Python 3.8+** installed.

### 2. Install Dependencies
Navigate to the `RecommendationSystem/` folder and run:
```bash
pip install -r requirements.txt
```

### 3. Preprocess Dataset
You need to download the datasets and preprocess them. You can do this in two ways:

**Option A (Terminal):**
Run the script to download raw TMDB data, merge the movies and credits, tokenize features, apply word stemming, and output `movies.pkl`:
```bash
python dataset/download_and_preprocess.py
```

**Option B (Streamlit UI):**
Simply start the Streamlit application; it will detect that the data is missing and provide a one-click setup button to download and clean the dataset in the background!

### 4. Run the Streamlit Application
Launch the dev server:
```bash
streamlit run app.py
```
A browser window should automatically open at `http://localhost:8501`.

---

## 🔑 TMDB API Key Configuration
By default, CineMatch comes with a demonstration TMDB API key to fetch high-quality posters. If you prefer to use your own key:
1. Obtain an API key (v3) from [The Movie Database (TMDb)](https://www.themoviedb.org/).
2. Paste the key in the **TMDB API Key** field in the sidebar of the app.
3. If no key is provided, the system falls back to offline mode and dynamically generates custom gradient SVG posters for the movies.

---

## 🧠 Recommendation Logic
1. **Feature Engineering**: Features like `genres`, `keywords`, `cast` (top 3 actors), and `director` are cleaned by removing spaces (e.g. "Johnny Depp" -> "JohnnyDepp").
2. **Tag Assembly**: A `tags` column is created by joining the movie overview words, genres, keywords, cast, and director list.
3. **Stemming**: Words are stemmed (e.g. "activities" -> "activ", "runs" -> "run") using `PorterStemmer` to improve overlap accuracy.
4. **Vectorization**: The tags are converted to a sparse matrix of token counts using `CountVectorizer` (limit of 5,000 top words, excluding English stop words).
5. **Similarity**: Cosine Similarity is computed dynamically on startup (completed in <1 second for 5,000 movies), avoiding the storage of a heavy 200MB similarity matrix.
