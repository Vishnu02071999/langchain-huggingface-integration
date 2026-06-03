from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv # helps in loading secret key from env file

load_dotenv() # this will load the environment variables from the .env file in the current directory.

llm =HuggingFaceEndpoint(repo_id="meta-llama/Llama-3.1-8B-Instruct",task="text-generation") # you can specify the repo you want to use here

model=ChatHuggingFace(llm=llm) # this will create a chat model using the HuggingFaceEndpoint you specified
result=model.invoke("What is the capital of India?") # this will return a response from the model, you can pass a prompt to it as well.
print(result.content)