from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from app.settings import settings
from app.state import AgentState

llm = ChatGoogleGenerativeAI(model=settings.MODEL_NAME, google_api_key=settings.GOOGLE_API_KEY)

def risk_node(state: AgentState):
    """
    The Risk Officer.
    Analyzes the Quant and Research data to find dangers.
    """
    print("--- [RISK] Analyzing data for Red Flags ---")
    
    prompt = ChatPromptTemplate.from_template(
        """You are a conservative Risk Officer. 
        Analyze the following data for {ticker}:
        
        QUANT DATA: {quant_data}
        RESEARCH NEWS: {research_summary}
        
        Identify 3 critical risks (Financial, Market, or Regulatory).
        Be concise and skeptical."""
    )
    
    chain = prompt | llm
    result = chain.invoke({
        "ticker": state["ticker"],
        "quant_data": state["quant_data"],
        "research_summary": state["research_summary"]
    })
    
    return {"risk_assessment": result.content}