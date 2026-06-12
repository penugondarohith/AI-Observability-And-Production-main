from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Agent API")

class QueryRequest(BaseModel):
    query: str

@app.post("/chat")
async def chat_endpoint(request: QueryRequest):
    # In a real app, this invokes the LangChain/LangGraph agent
    return {"response": f"Echoing back your AI request: {request.query}", "status": "success"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
