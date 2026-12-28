
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

template = ChatPromptTemplate.from_messages([
    ('system', 'You are a translator. Translate the given text into {language}. Return only the translated text.'),
    ('human', '{query}')
])

st.title("AI Language Translator")

choice = st.selectbox(
    "Select your language:",
    ["Telugu", "Tamil", "Malayalam", "Hindi"]
)

inp = st.text_input("Enter your text")

if st.button("Translate"):
    if inp:
        prompt = template.invoke({
            'language': choice,
            'query': inp
        })

        res = model.invoke(prompt)

        st.subheader("Translated Text")
        st.write(res.content)
    else:
        st.warning("Please enter some text.")
