import streamlit as st
import pickle
import pandas as pd
import requests
import os

# OMDb API key
API_KEY = "e14fe759"

# Function to fetch poster from OMDb
def fetch_poster(movie_title):
    url = f"http://www.omdbapi.com/?t={movie_title}&apikey={API_KEY}"
    response = requests.get(url)
    data = response.json()
    if data.get('Response') == 'True' and data.get('Poster') and data.get('Poster') != 'N/A':
        return data['Poster']
    else:
        return "https://via.placeholder.com/300x450?text=No+Poster"

# Function to download pickle files if not present
def download_file(url, filename):
    if not os.path.exists(filename):
        r = requests.get(url)
        with open(filename, "wb") as f:
            f.write(r.content)

# URLs for pickle files (replace with your hosted files)
download_file("https://huggingface.co/your_username/movie_list.pkl", "movie_list.pkl")
download_file("https://huggingface.co/your_username/similarity.pkl", "similarity.pkl")

# Load movie dictionary and similarity matrix
with open("movie_list.pkl", "rb") as f:
    movies_dict = pickle.load(f)
movies_list = pd.DataFrame(movies_dict)

with open("similarity.pkl", "rb") as f:
    similarity = pickle.load(f)

# Recommendation function
def recommend(movie_name):
    movie_index = movies_list[movies_list['title'] == movie_name].index[0]
    distances = similarity[movie_index]
    movies_indices = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_indices:
        movie_title = movies_list.iloc[i[0]].title
        recommended_movies.append(movie_title)
        poster_url = fetch_poster(movie_title)
        recommended_posters.append(poster_url)

    return recommended_movies, recommended_posters

# Streamlit App
st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    'Select a movie you like:',
    movies_list['title'].values
)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)
    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            st.text(names[idx])
            st.image(posters[idx])





