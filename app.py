import streamlit as st
import requests
from model import recommend

st.title("🎬 Movie Recommender System")

# Movie list (example)
movie_list = ["Toy Story (1995)", "Jurassic Park (1993)", "Forrest Gump (1994)"]

selected_movie = st.selectbox("Select a movie:", movie_list)

# ✅ Only ONE function (correct)
def fetch_poster(movie_name):
    api_key = "f8c7374f"

    # remove year (important)
    movie_name = movie_name.split('(')[0]

    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={api_key}"
    data = requests.get(url).json()

    if data["Response"] == "True" and data["Poster"] != "N/A":
        return data["Poster"]
    else:
        return "https://via.placeholder.com/150"


if st.button("Recommend"):
    recommendations = recommend(selected_movie)

    cols = st.columns(5)

    for i in range(min(5, len(recommendations))):
        with cols[i]:
            st.text(recommendations[i])
            st.image(fetch_poster(recommendations[i]))