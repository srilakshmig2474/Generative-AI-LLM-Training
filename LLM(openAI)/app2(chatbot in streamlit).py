#streamlit 
# step 1: langchain framework(langchain) (to intract with ll)
from langchain_openai import ChatOpenAI
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

# step 2: llm api key -> LLM(Large Language Model) (openai/groq/hugging face/gemini/anthropic)
model = ChatOpenAI(model = 'gpt-4o',temperature=0.5, max_tokens=100)

# li = []

#while True:
 #   prompt = input('enter your prompt')
  #  li.append(prompt)
   # result = model.invoke(li)
    #li.append(result)
    #print(result.content) 

# step 3: user query(prompt)
prompt = st.text_input('enter your prompt')
result = model.invoke(prompt)
if st.button("Submit"):
    st.write(result.content)


# step 4: result
#print(result)