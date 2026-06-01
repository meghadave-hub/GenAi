from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)
topic = input("enter topic"),
marks = input("enter marks"),
difficulty = input("enter difficulty")
prompt = ChatPromptTemplate.from_messages(
    [
    ("system","you are a helpful assistant"),
    ("user","create a quetion paper on topic {topic},of marks {marks} and difficulty level {difficulty}")
    ]
)
chain = prompt | client

response = chain.invoke(
    {
        "topic": "react.js",
        "marks": "100",
        "difficulty": "medium"
    }
)
print(response.content)

