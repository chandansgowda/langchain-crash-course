from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
import sys

load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
    sys.exit("Missing OPENAI_API_KEY in your .env file")

model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
)

question = input("Ask a question: ")
result = model.invoke(question)

print(result.content)