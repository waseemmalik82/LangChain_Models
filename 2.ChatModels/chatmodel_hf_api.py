from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id= "zai-org/GLM-5.1",
    task ="text-genration"

)

model = ChatHuggingFace(llm = llm)
result = model.invoke("what is the capital of pakistan")

print(result.content)
