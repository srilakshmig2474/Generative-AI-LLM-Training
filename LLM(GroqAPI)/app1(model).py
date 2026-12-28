from langchain_groq import ChatGroq
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
    max_tokens=100
)

st.title("My AI Chat Application")

prompt = st.text_input("Enter your prompt")

if st.button("Submit"):
    if prompt:
        result = model.invoke(prompt)
        st.write(result.content)
    else:
        st.warning("Please enter a prompt")