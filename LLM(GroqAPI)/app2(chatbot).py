from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1,
)

#memory
li=[]

while True:
    prompt=input("enter your prompt ")
    li.append(prompt)
    if prompt=='Quit':
        break
    result=model.invoke(li)
    li.append(result)
    print(result.content)

