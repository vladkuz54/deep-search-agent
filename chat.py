from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

import streamlit as st

from graph.graph import app

st.set_page_config(page_title="Deep Search Agent", page_icon="🔎")
st.title("🔎 Deep Search Agent")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle new user input
if prompt := st.chat_input("Ask me anything to research..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Researching..."):
            result = app.invoke(input={"user_input": prompt})
            answer = result.get("summary", "Sorry, I couldn't find an answer.")
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
