import streamlit as st
from openai import OpenAI

# This page shows AI streaming
# AI writes the answer step by step

st.title("Week 10 – Streaming AI Chat")

# Create client
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# Create memory list for chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User writes a message here
prompt = st.chat_input("Say something")

# If the user sends a message
if prompt:
    # Save user's message to memory
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Show the message on screen
    with st.chat_message("user"):
        st.markdown(prompt)

    # Ask AI with streaming mode
    completion = client.chat.completions.create(
        model="gpt-4o",
        messages=st.session_state.messages,
        stream=True          # streaming makes the text appear slowly
    )

    full_reply = ""

    # Show streaming text as it appears
    with st.chat_message("assistant"):
        container = st.empty()
        for chunk in completion:
            delta = chunk.choices[0].delta
            if delta.content:
                full_reply += delta.content
                container.markdown(full_reply)

    # Save AI full answer to memory
    st.session_state.messages.append({"role": "assistant", "content": full_reply})
