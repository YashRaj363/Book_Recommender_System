
import streamlit as st
import pickle
import numpy as np

# Set page config
st.set_page_config(page_title='Book Recommender', layout='wide')

@st.cache_resource
def load_data():
    popular_df = pickle.load(open('popular.pkl', 'rb'))
    pt = pickle.load(open('pt.pkl', 'rb'))
    books = pickle.load(open('books.pkl', 'rb'))
    # Load npz file
    similarity_scores = np.load('similarity_scores.npz')['data']
    return popular_df, pt, books, similarity_scores

popular_df, pt, books, similarity_scores = load_data()

def recommend(book_name):
    index = np.where(pt.index == book_name)[0][0]
    similar_items = sorted(list(enumerate(similarity_scores[index])), key=lambda x: x[1], reverse=True)[1:6]
    
    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))
        data.append(item)
    return data

st.title('📚 Book Recommender System')

# Top 50 Books Section
st.header('Top 50 Popular Books')
if st.checkbox('Show Popular Books'):
    cols = st.columns(5)
    for i in range(len(popular_df.head(50))):
        with cols[i % 5]:
            st.image(popular_df.iloc[i]['Image-URL-M'])
            st.text(popular_df.iloc[i]['Book-Title'])
            st.text(popular_df.iloc[i]['Book-Author'])

# Recommendation Section
st.header('Get Recommendations')
book_list = pt.index.values
selected_book = st.selectbox("Type or select a book from the dropdown", book_list)

if st.button('Recommend'):
    recommendations = recommend(selected_book)
    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.image(recommendations[i][2])
            st.markdown(f"**{recommendations[i][0]}**")
            st.text(recommendations[i][1])