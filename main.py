import streamlit as st
import pickle
import pandas as pd
import difflib

similarity = pickle.load(open('similarity_model.sav', 'rb'))
df = pickle.load(open('movies_df.sav', 'rb'))
st.title("🎬 Movie Recommendation System")

movie_name = st.text_input("Enter your favourite movie")

if st.button("Recommend Movies"):

    list_of_all_titles = df['title'].tolist()

    find_close_match = difflib.get_close_matches(movie_name, list_of_all_titles)

    if len(find_close_match) == 0:
        st.write("Movie not found")
    else:

        close_match = find_close_match[0]

        index_of_the_movie = df[df.title == close_match]['index'].values[0]

        similarity_score = list(enumerate(similarity[index_of_the_movie]))

        sorted_similar_movies = sorted(similarity_score, key=lambda x: x[1], reverse=True)

        st.subheader("Recommended Movies:")

        i = 1

        for movie in sorted_similar_movies:

            index = movie[0]

            title_from_index = df[df.index == index]['title'].values[0]

            if i < 20:
                st.write(str(i) + ". " + title_from_index)
                i += 1