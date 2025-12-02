import streamlit as st
from openai import OpenAI

# This page shows a simple example
# User writes a question and AI gives a short answer

st.title("Week 10 – Basic OpenAI Chat Example")

# Create OpenAI client using the API key from secrets
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# Input field where user writes the question
prompt = st.text_input("Ask something:")

# When user clicks the button, we send the question to AI
if st.button("Send") and prompt:
    response = client.chat.completions.create(
        model="gpt-4o-mini",        # small and fast model
        messages=[{"role": "user", "content": prompt}]
    )

    # Show the answer from AI
    st.subheader("AI Response:")
    st.write(response.choices[0].message.content)
