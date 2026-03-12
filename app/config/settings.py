from dotenv import load_dotenv
import os
load_dotenv()

class Settings:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    
    ALLOWED_MODELS = [
        "openai/gpt-oss-120b",
        "llama-3.3-70b-versatile",
        "moonshotai/kimi-k2-instruct-0905"
    ]

settings = Settings()

