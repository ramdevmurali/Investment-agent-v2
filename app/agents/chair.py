from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from app.settings import settings
from app.state import AgentState

llm = ChatGoogleGenerativeAI(model=settings.MODEL_NAME, google_api_key=settings.GOOGLE_API_KEY)

def chair_node(state: AgentState):
    """
    The Committee Chair.
    Writes the final investment memo.
    """
    print("--- [CHAIR] Writing Final Report ---")
    
    prompt = ChatPromptTemplate.from_template(
        """You are the Chair of the Investment Committee.
        Write a professional investment memo for {ticker} based on the team's findings.
        
        Technical Metrics: {quant_data}
        Market Narrative: {research_summary}
        Risk Warnings: {risk_assessment}
        
        Structure:
        1. Executive Summary
        2. Financial Analysis
        3. Market Sentiment
        4. Risk Factors
        5. Final Verdict (Buy/Sell/Hold)
        """
    )
    
    chain = prompt | llm
    result = chain.invoke({
        "ticker": state["ticker"],
        "quant_data": state["quant_data"],
        "research_summary": state["research_summary"],
        "risk_assessment": state["risk_assessment"]
    })
    
    return {"final_report": result.content}