from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id = 'Rta-AILabs/Nandi-Mini-150M-Instruct',
    task = "text-generation",
    pipeline_kwargs= {"temperature": 0.5, "max_new_tokens": 100}
) 


model = ChatHuggingFace(llm=llm)
result = model.invoke("what is the capital if pakistan")
print(result.content)
