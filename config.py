import os
from dotenv import load_dotenv  # type: ignore

load_dotenv()


class Env:

    # Static variables for .env keys
    FACEBOOK_EMAIL_1: str = os.getenv("FACEBOOK_EMAIL_1")
    FACEBOOK_PASSWORD_1: str = os.getenv("FACEBOOK_PASSWORD_1")
    FACEBOOK_EMAIL_2: str = os.getenv("FACEBOOK_EMAIL_2", "")
    FACEBOOK_PASSWORD_2: str = os.getenv("FACEBOOK_PASSWORD_2", "")
    FACEBOOK_EMAIL_3: str = os.getenv("FACEBOOK_EMAIL_3", "")
    FACEBOOK_PASSWORD_3: str = os.getenv("FACEBOOK_PASSWORD_3", "")
    
    # Daftar akun yang tersedia
    FACEBOOK_ACCOUNTS: list = [
        {"email": FACEBOOK_EMAIL_1, "password": FACEBOOK_PASSWORD_1},
        {"email": FACEBOOK_EMAIL_2, "password": FACEBOOK_PASSWORD_2},
        {"email": FACEBOOK_EMAIL_3, "password": FACEBOOK_PASSWORD_3},
    ]
    
    # Filter akun kosong
    FACEBOOK_ACCOUNTS = [acc for acc in FACEBOOK_ACCOUNTS if acc["email"] and acc["password"]]
    
    HEADLESS: bool = str(os.getenv("HEADLESS", "false")).lower() == "true"
    SLOW_MO_MS: int = int(os.getenv("SLOW_MO_MS", "500"))
    MAX_POSTS_TO_SCRAPE: int = int(os.getenv("MAX_POSTS_TO_SCRAPE", "200"))
    SCRAPE_DELAY_MS: int = int(os.getenv("SCRAPE_DELAY_MS", "1000"))
    LOOP_INTERVAL: int = int(os.getenv("LOOP_INTERVAL", "30"))
    LOOP_TYPE: str = os.getenv("LOOP_TYPE", "continuous")
    VIEWPORT_SIZE: str = os.getenv("VIEWPORT_SIZE", "414,896")

    # Logging configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "DEBUG").upper()

    # AI configuration
    AI_API_KEY: str = os.getenv("AI_API_KEY")
    AI_ENDPOINT: str = os.getenv("AI_ENDPOINT")
    AI_MODEL: str = os.getenv("AI_MODEL")
    AI_TEMPERATURE: float = float(os.getenv("AI_TEMPERATURE", "0.6"))
    AI_MAX_TOKENS: int = int(os.getenv("AI_MAX_TOKENS", "1024"))