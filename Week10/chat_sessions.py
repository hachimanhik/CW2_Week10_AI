import streamlit as st
from openai import OpenAI

# This page shows a chat with memory
# AI remembers past messages in the same session

st.title("Week 10 – Chat with Memory")

# Create client
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# Create memory list if it does not exist yet
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages on the screen
# This keeps the chat history visible
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User writes a new message here
prompt = st.chat_input("Say something")

# If the user sends a message
if prompt:
    # Add user's message to memory
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Show user's message on the screen
    with st.chat_message("user"):
        st.write(prompt)

    # Ask the AI using the full chat history
    reply = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=st.session_state.messages
    ).choices[0].message.content

    # Show AI's message
    with st.chat_message("assistant"):
        st.write(reply)

    # Save AI message to memory so it stays in chat history
    st.session_state.messages.append({"role": "assistant", "content": reply})
