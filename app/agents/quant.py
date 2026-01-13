import yfinance as yf
from app.state import AgentState

def quant_node(state: AgentState):
    """
    The Quantitative Analyst.
    Fetches technical data using yFinance.
    """
    ticker = state["ticker"]
    print(f"--- [QUANT] Gathering metrics for {ticker} ---")
    
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        # Extract key metrics safely
        data = {
            "price": info.get("currentPrice"),
            "market_cap": info.get("marketCap"),
            "pe_ratio": info.get("trailingPE"),
            "forward_pe": info.get("forwardPE"),
            "fifty_two_week_high": info.get("fiftyTwoWeekHigh"),
            "recommendation": info.get("recommendationKey", "none")
        }
        return {"quant_data": data}
        
    except Exception as e:
        print(f"--- [QUANT] Error: {e} ---")
        return {"quant_data": {"error": str(e)}}