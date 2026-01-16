from fastapi import FastAPI
from app.workflow.graph import create_graph
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="LangGraph Investment Agent V3 (Self-Correcting)")
graph = create_graph()

class Request(BaseModel):
    ticker: str

@app.post("/analyze")
async def analyze(request: Request):
    # Initialize state with retries set to 0
    initial_state = {
        "ticker": request.ticker,
        "retries": 0,
        "quant_data": {},
        "research_summary": "",
        "risk_assessment": "",
        "final_report": ""
    }
    
    result = graph.invoke(initial_state)
    
    # If the graph ended early (max retries), handle it gracefully
    final_output = result.get("final_report", "Analysis Failed: Invalid Ticker (Max Retries Reached)")
    
    return {
        "ticker": result["ticker"], # This might be different from input if Validator fixed it!
        "final_report": final_output
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)