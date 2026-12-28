from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

load_dotenv()

model = ChatGroq(model = "openai/gpt-oss-20b")

template = ChatPromptTemplate([('system', 'You are a translater and please translate into {language}'),
    ('user', '{query}')])
inp = st.text_input("enter your query")
prompt = template.invoke({'language':'telugu','query':inp})

res = model.invoke(prompt)

#print(res.content)
st.write(res.content)