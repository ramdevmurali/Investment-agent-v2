from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GOOGLE_API_KEY: str
    TAVILY_API_KEY: str
    # FIX: Switch to the most stable model alias to bypass the 404 error
    MODEL_NAME: str = "gemini-flash-latest" 
    
    class Config:
        env_file = ".env"

settings = Settings()