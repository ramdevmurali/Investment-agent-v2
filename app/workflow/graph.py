from langgraph.graph import StateGraph, END
from app.state import AgentState

# Import all Agent Nodes
from app.agents.quant import quant_node
from app.agents.researcher import research_node
from app.agents.risk import risk_node
from app.agents.chair import chair_node
from app.agents.validator import validator_node

def route_quant_result(state: AgentState):
    """
    Logic Gate: Decides where to go next based on Quant Agent's output.
    """
    data = state.get("quant_data", {})
    
    # 1. Check if the Quant Agent explicitly reported an error
    error = data.get("error")
    
    if error:
        print(f"   [GRAPH] Detected error: {error}")
        
        # 2. Circuit Breaker: Check if we have retried too many times
        current_retries = state.get("retries", 0)
        if current_retries >= 3:
            print("   [GRAPH] Max retries reached. Stopping execution.")
            return "end" # Stop the graph
        
        # 3. If retries < 3, go to Validator to fix the ticker
        print("   [GRAPH] Routing to Validator for repair.")
        state["error_message"] = str(error)
        return "validator"
    
    # 4. Happy Path: No error, proceed to Research
    print("   [GRAPH] Data valid. Proceeding to Research.")
    return "researcher"

def create_graph():
    # 1. Initialize Graph
    workflow = StateGraph(AgentState)

    # 2. Add Nodes
    workflow.add_node("quant", quant_node)
    workflow.add_node("validator", validator_node)
    workflow.add_node("researcher", research_node)
    workflow.add_node("risk", risk_node)
    workflow.add_node("chair", chair_node)

    # 3. Set Entry Point
    workflow.set_entry_point("quant")

    # 4. Define Edges
    
    # Conditional Edge: Quant -> (Validator OR Researcher OR End)
    workflow.add_conditional_edges(
        "quant",
        route_quant_result,
        {
            "validator": "validator",
            "researcher": "researcher",
            "end": END
        }
    )
    
    # Repair Loop: Validator -> Quant (Try again with new ticker)
    workflow.add_edge("validator", "quant")

    # Linear Chain: Researcher -> Risk -> Chair -> End
    workflow.add_edge("researcher", "risk")
    workflow.add_edge("risk", "chair")
    workflow.add_edge("chair", END)

    # 5. Compile
    return workflow.compile()