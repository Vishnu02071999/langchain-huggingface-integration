# langchain-huggingface-integration

This project demonstrates how to integrate Hugging Face Large Language Models (LLMs) with LangChain using the langchain_huggingface package.

# Overview

The application connects to the Hugging Face Inference API, loads the Meta Llama 3.1 8B Instruct model, and performs a simple question-answering task using LangChain's chat interface.

# Features
Load environment variables securely using .env
Connect to Hugging Face hosted models
Use LangChain's ChatHuggingFace wrapper
Generate responses through a conversational interface
Simple and beginner-friendly implementation

# Code Example
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of India?")

print(result.content)

# Prerequisites

Install the required dependencies:

pip install langchain langchain-huggingface python-dotenv

Create a .env file and add your Hugging Face API token:

HUGGINGFACEHUB_API_TOKEN=your_api_token_here

# Output

Example:

The capital of India is New Delhi.

# Learning Outcomes

Through this implementation, you will learn:

How LangChain abstracts interactions with LLMs
How to connect Hugging Face models to LangChain
The difference between chat models and completion models
Best practices for handling API credentials using environment variables

# Technologies Used
Python
LangChain
Hugging Face Inference API
Meta Llama 3.1 8B Instruct
Python Dotenv

This project serves as a great starting point for building conversational AI applications using open-source LLMs and the LangChain ecosystem.
