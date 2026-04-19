from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model= 'gpt-5-chat-latest')

result = model.invoke("what is the capital of pakistan")

print(result.content)
