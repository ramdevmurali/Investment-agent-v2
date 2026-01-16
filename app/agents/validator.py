from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from app.settings import settings
from app.state import AgentState

llm = ChatGoogleGenerativeAI(model=settings.MODEL_NAME, google_api_key=settings.GOOGLE_API_KEY)

def validator_node(state: AgentState):
    """
    The Ticker Validator.
    Triggered when Quant fails. It attempts to fix the ticker symbol.
    """
    bad_ticker = state["ticker"]
    error = state.get("error_message", "Unknown Error")
    current_retries = state.get("retries", 0)
    
    print(f"--- [VALIDATOR] Fixing ticker '{bad_ticker}' (Retry {current_retries + 1}/3) ---")
    
    # Ask the LLM to fix the user's typo
    prompt = ChatPromptTemplate.from_template(
        """You are a Financial Data Assistant. The user provided an invalid ticker symbol: '{ticker}'.
        The tool returned this error: {error}.
        
        Your job is to deduce the CORRECT stock ticker symbol.
        
        Examples:
        - Input: 'Google' -> Output: 'GOOGL'
        - Input: 'TESLA' -> Output: 'TSLA'
        - Input: 'NVDIA' -> Output: 'NVDA'
        
        Return ONLY the corrected ticker symbol. No Markdown, no explanation."""
    )
    
    chain = prompt | llm
    result = chain.invoke({"ticker": bad_ticker, "error": error})
    
    # Sanitize the output
    fixed_ticker = result.content.strip().upper()
    print(f"--- [VALIDATOR] Proposed Fix: {fixed_ticker} ---")
    
    # Update the state with the new ticker and increment retries
    return {
        "ticker": fixed_ticker,
        "retries": current_retries + 1,
        "error_message": None # Clear the error so Quant can try again clean
    }