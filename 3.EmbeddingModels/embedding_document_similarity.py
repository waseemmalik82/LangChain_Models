from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = OpenAIEmbeddings(model= 'text-embedding-3-small', dimensions=300)


roles = [
    "Batsman scores runs",
    "Bowler takes wickets",
    "Fielder saves runs",
    "Umpire makes decisions"
]

query = 'tell me about batsman'

doc_embedding = embedding.embed_documents(roles)
query_embedding = embedding.embed_query(query)

scores = cosine_similarity([query_embedding], doc_embedding)[0]
index, score = sorted(list(enumerate(scores)), key=lambda x:x[1])[-1]

print(query)
print(roles[index])
print("Simlarity score is :", score)


