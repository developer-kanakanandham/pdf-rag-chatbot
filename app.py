import os
import streamlit as st
from vector_store import get_or_create_vector_store
from rag_chain import generate_answer

st.set_page_config(
    page_title="RAG Bot",
    page_icon="📚",
    layout="wide"
)


@st.cache_resource
def load_vector_store():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_file = os.path.join(base_dir, "chroma_db")
    return get_or_create_vector_store(chunks=[], persist_directory=db_file)

v_store = load_vector_store()

if "messages" not in st.session_state:
    st.session_state.messages = []


# Display title and caption only when chat is empty
if len(st.session_state.messages) == 0:
    st.markdown(
        """
        <div style="
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            margin-top: 10px;
            margin-bottom: 40px;
        ">
            <h1 style="margin: 0;">
                📚 RAG Bot
            </h1>
            <p style="color: gray; margin: 0;">
                Ask questions grounded strictly in your indexed PDF documents.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


if prompt := st.chat_input("Ask a question about your documents..."):

    # Save user message immediately
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Immediately refresh to hide the title and caption
    st.rerun()

# Display messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Generate AI response if the latest message is from the user
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":

    prompt = st.session_state.messages[-1]["content"]

    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating response..."):
            response = generate_answer(prompt, v_store)
            st.markdown(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()











