from typing import TypedDict, Annotated, List, Dict, Any
import operator

# This is the "Blackboard" that all agents read from and write to.
class AgentState(TypedDict):
    ticker: str
    # 'operator.add' tells LangGraph: "Don't overwrite this list, append to it"
    messages: Annotated[List[str], operator.add] 
    
    # Financial Data (Quant Output)
    quant_data: Dict[str, Any]
    
    # Research Data (Researcher Output)
    research_summary: str
    
    # Risk Analysis (Risk Output)
    risk_assessment: str
    
    # Final Output
    final_report: str