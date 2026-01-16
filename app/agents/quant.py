import yfinance as yf
from app.state import AgentState

def quant_node(state: AgentState):
    ticker = state["ticker"]
    print(f"--- [QUANT] Gathering metrics for {ticker} ---")
    
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        # --- CRITICAL VALIDATION ---
        # Check if we actually got a price. If not, the ticker is likely wrong.
        price = info.get("currentPrice")
        if price is None:
            print(f"   [QUANT] Validation Failed: No price found for '{ticker}'")
            return {"quant_data": {"error": "Invalid Ticker or No Data"}}
        
        # If we get here, data is valid
        data = {
            "price": price,
            "market_cap": info.get("marketCap"),
            "pe_ratio": info.get("trailingPE"),
            "forward_pe": info.get("forwardPE"),
            "52_week_high": info.get("fiftyTwoWeekHigh"),
            "recommendation": info.get("recommendationKey", "none")
        }
        return {"quant_data": data}
        
    except Exception as e:
        print(f"   [QUANT] Exception: {e}")
        return {"quant_data": {"error": str(e)}}