
import streamlit as st
import pandas as pd
import numpy as np
import faiss

from sentence_transformers import SentenceTransformer

st.set_page_config(
    page_title="College Helpdesk AI",
    page_icon="🎓",
    layout="centered"
)

@st.cache_data
def load_data():
    return pd.read_csv("college_faq.csv")

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

@st.cache_resource
def create_search_index():
    data = load_data()
    model = load_model()

    questions = data["Question"].tolist()

    embeddings = model.encode(
        questions,
        normalize_embeddings=True
    )

    embeddings = np.array(embeddings, dtype="float32")

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    return index, model

def get_answer(user_question):
    index, model = create_search_index()

    query_embedding = model.encode(
        [user_question],
        normalize_embeddings=True
    )

    query_embedding = np.array(query_embedding, dtype="float32")

    scores, indices = index.search(query_embedding, 1)

    score = float(scores[0][0])
    matched_index = int(indices[0][0])

    if score < 0.40:
        return "Sorry, I couldn't find a relevant answer. Please contact the college administration."

    data = load_data()
    return data.iloc[matched_index]["Answer"]

st.title("🎓 College Helpdesk AI")

st.write("Welcome! Ask me anything about our college.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Student question input
user_question = st.chat_input("Ask your college question...")

if user_question:
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.write(user_question)

    answer = get_answer(user_question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)
