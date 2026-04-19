from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv


load_dotenv()

embedding = OpenAIEmbeddings(model= 'text-embedding-3-small', dimensions= 32)

documents = [

            " lahore is the capital of punjab"
            " peshwar is the capital of kpk"
            " karachi is the capital of sindh"

]

result = embedding.embed_documents(documents)

print(str(result))
