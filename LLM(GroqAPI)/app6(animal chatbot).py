from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

load_dotenv()

model = ChatGroq(model = "openai/gpt-oss-20b")

template = ChatPromptTemplate([    ('user', 'Write about {animal} in {lines} lines.')])

# choice = st.selectbox(
#     "Select your language:",
#     ["Telugu", "Tamil", "Malayalam", "Hindi"]
# )
Animals = st.selectbox(
    "Name of Animal:",
    ["Dog","Cat","Rabbit","Tortoise","peacock"]
)
Lines = st.selectbox(
    "Number of Lines",
    [2,4,6,8,10]
)
#inp = st.text_input("enter your query")
prompt = template.invoke({'animal':Animals,'lines':Lines})

res = model.invoke(prompt)

#print(res.content)
st.write(res.content)