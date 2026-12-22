from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model='gpt-4o')

#prompts in langchain
#list of tuples
#prompt=[('system','behave like a javascript developer'),('write a program to sort an arra')] 
# list  of dictionary
while True:
    s_inp=input('enter system content ')
    u_inp=input('enter user content')
    prompt=[{'role':'user','content':s_inp},{'role':'user','content':u_inp}]

    result=model.invoke(prompt)
    print(result.content)
