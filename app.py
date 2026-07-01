import streamlit as st
from helper import recommend, movies

# ---------------- Page Configuration ----------------

st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide"
)

# ---------------- Load CSS ----------------

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- Hero Section ----------------

st.markdown("""
<div class="hero">
    <h1>🎬 CineMatch AI</h1>
    <h3>Discover Your Next Favorite Movie with Artificial Intelligence</h3>
</div>
""", unsafe_allow_html=True)

# ---------------- Search ----------------

st.subheader("🔍 Search Movie")

selected_movie = st.selectbox(
    "",
    movies["title"].values,
    index=0
)

st.write("")

# ---------------- Recommend Button ----------------

if st.button("🎥 Recommend Movies", use_container_width=True):

    recommendations = recommend(selected_movie)

    st.markdown("## 🍿 Recommended For You")

    cols = st.columns(5)

    for col, movie in zip(cols, recommendations):

        with col:

            st.markdown(f"""
            <div class="movie-card">
                <div class="poster">🎬</div>
                <div class="movie-name">{movie}</div>
            </div>
            """, unsafe_allow_html=True)

# ---------------- Footer ----------------

st.markdown("<br><hr>", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    A Movie Recommender by Manikanta
</div>
""", unsafe_allow_html=True)