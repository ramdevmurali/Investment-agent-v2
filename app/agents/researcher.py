from tavily import TavilyClient
from app.settings import settings
from app.state import AgentState

tavily = TavilyClient(api_key=settings.TAVILY_API_KEY)

def research_node(state: AgentState):
    """
    The Market Researcher.
    Uses Tavily to find recent news and sentiment.
    """
    ticker = state["ticker"]
    print(f"--- [RESEARCH] Searching news for {ticker} ---")
    
    try:
        # We want a concise context for the LLM
        query = f"{ticker} stock news analysis sentiment 2024 2025"
        response = tavily.search(query=query, search_depth="advanced", max_results=5)
        
        # Format results into a single string
        context = "\n".join([
            f"- {result['content']}" for result in response['results']
        ])
        
        return {"research_summary": context}
        
    except Exception as e:
        print(f"--- [RESEARCH] Error: {e} ---")
        return {"research_summary": "Research failed or API key invalid."}