import streamlit as st
import pandas as pd

st.set_page_config(page_title="MovieMatch", page_icon="🎬")
st.sidebar.title("MovieMatch")

st.sidebar.info(
    """
    Recommendation System

    Technologies Used:
    - Python
    - Pandas
    - Streamlit

    Category:
    Content-Based Filtering
    """
)

st.title("🎬 MovieMatch")
st.subheader("Simple Movie Recommendation System")
st.write(
    """
    This recommendation system suggests movies
    based on the user's preferred genre.
    It uses content-based filtering principles
    to provide relevant recommendations.
    """
)

movies = {
    "Movie": [
        "Avengers Endgame",
        "Iron Man",
        "Doctor Strange",
        "Spider-Man No Way Home",
        "John Wick",
        "The Dark Knight",
        "Top Gun Maverick",
        "Interstellar",
        "Inception",
        "Avatar",
        "The Martian",
        "Dune",
        "Titanic",
        "The Notebook",
        "La La Land",
        "Coco",
        "Frozen",
        "Toy Story",
        "Finding Nemo",
        "Inside Out"
    ],

    "Genre": [
        "Action",
        "Action",
        "Fantasy",
        "Action",
        "Action",
        "Action",
        "Action",
        "Sci-Fi",
        "Sci-Fi",
        "Sci-Fi",
        "Sci-Fi",
        "Sci-Fi",
        "Romance",
        "Romance",
        "Romance",
        "Animation",
        "Animation",
        "Animation",
        "Animation",
        "Animation"
    ],

    "Rating": [
        8.4,
        7.9,
        7.5,
        8.2,
        7.4,
        9.0,
        8.3,
        8.7,
        8.8,
        7.8,
        8.0,
        8.1,
        7.9,
        7.8,
        8.0,
        8.4,
        7.4,
        8.3,
        8.2,
        8.1
    ]
}

df = pd.DataFrame(movies)

genre = st.selectbox(
    "Choose a genre",
    df["Genre"].unique()
)

recommendations = df[df["Genre"] == genre]

st.success(f"Top {genre} Recommendations")

for _, row in recommendations.iterrows():
    st.write(
        f"🎬 {row['Movie']} | ⭐ Rating: {row['Rating']}"
    )