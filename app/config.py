from dotenv import load_dotenv
import os

load_dotenv()

class Settings:

    PROJECT_NAME = "AI Ebook Seller"

    DATABASE_URL = "sqlite:///database/database.db"

    SECRET_KEY = os.getenv("SECRET_KEY", "CHANGE_ME")

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")


settings = Settings()