from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name = 'sentence-transformers/all-MiniLM-L6-v2')

documents = [

            " lahore is the capital of punjab"
            " peshwar is the capital of kpk"
            " karachi is the capital of sindh"

]

vector = embedding.embed_documents(documents)
print(str(vector))
