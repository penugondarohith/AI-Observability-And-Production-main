import os
from langsmith import Client
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

def push_prompt_to_hub():
    client = Client()
    prompt = ChatPromptTemplate.from_template("Tell me a brief {style} joke about {topic}.")

    try:
        url = client.push_prompt("gemini-joke-generator", object=prompt)
        print(f"Successfully pushed prompt! Access it here: {url}")
    except Exception as e:
        print("LangSmith API Key required to push prompts.")

if __name__ == "__main__":
    push_prompt_to_hub()
