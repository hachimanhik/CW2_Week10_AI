Week 10 - OpenaAI Page

In this folder there are three Streamplit apps
Each app shows one way to use the OpenAI API.

1. chat_basic.py 
In this page you just type a question and then AI gives an answer. The chat history is not saved.

How to run: 
Open the terminal of the project and type "streamlit run chat_basic.py"

2. chat_sessions.py 
In this page the app saves old messages. You can see the chat history and the AI can use it to answer. 

How to run:
Open the terminal of the project and type "streamlit run chat_sessions.py"

3. chat_streaming.py
In this page you will be able to see the streaming. Basically, you can see how AI writes the answers in real time. 

How to run:
Open the terminal of the project and type "streamlit run chat_streaming.py
"

Important.
You must add your own API key inside the file secrets.toml
Example:
OPENAI_API_KEY = "And here you type your API key"
