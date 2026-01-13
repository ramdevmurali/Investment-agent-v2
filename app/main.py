from fastapi import FastAPI
from app.workflow.graph import create_graph
from pydantic import BaseModel

app = FastAPI()
graph = create_graph()

class Request(BaseModel):
    ticker: str

@app.post("/analyze")
async def analyze(request: Request):
    # Initialize state
    initial_state = {"ticker": request.ticker}
    
    # Run the graph
    result = graph.invoke(initial_state)
    
    return {
        "ticker": request.ticker,
        "final_report": result["final_report"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)