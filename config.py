import os


class Config:
    """Configuration class for the AI Chatbot application"""

    # Flask configuration
    SECRET_KEY = (
        os.environ.get("SECRET_KEY") or "your-secret-key-change-this-in-production"
    )

    # OpenAI API configuration
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    OPENAI_MODEL = os.environ.get("OPENAI_MODEL") or "gpt-3.5-turbo"

    # Web scraping configuration
    MAX_SCRAPE_PAGES = int(os.environ.get("MAX_SCRAPE_PAGES", 5))
    REQUEST_TIMEOUT = int(os.environ.get("REQUEST_TIMEOUT", 30))
    USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"

    # RAG configuration
    MAX_RETRIEVAL_DOCS = int(os.environ.get("MAX_RETRIEVAL_DOCS", 3))
    SIMILARITY_THRESHOLD = float(os.environ.get("SIMILARITY_THRESHOLD", 0.1))
    TFIDF_MAX_FEATURES = int(os.environ.get("TFIDF_MAX_FEATURES", 1000))

    # Database configuration
    DATABASE_URL = os.environ.get("DATABASE_URL") or "sqlite:///chatbot.db"

    # Application settings
    DEBUG = os.environ.get("FLASK_DEBUG", "False").lower() == "true"
    HOST = os.environ.get("FLASK_HOST", "0.0.0.0")
    PORT = int(os.environ.get("FLASK_PORT", 5000))
