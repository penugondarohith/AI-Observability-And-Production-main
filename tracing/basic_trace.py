import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def run_traced_call():
    print("LangSmith Tracing is enabled via environment variables.")
    try:
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
        response = llm.invoke("Explain how LangSmith tracing works in one sentence.")
        print(response.content)
    except Exception as e:
        print("Set GEMINI_API_KEY to run the traced call.")

if __name__ == "__main__":
    run_traced_call()
