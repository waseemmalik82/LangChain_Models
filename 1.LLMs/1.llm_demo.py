from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model= 'gpt-5-chat-latest')

result = llm.invoke("what is the capital of Punjab")

print(result)