import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL                = os.getenv("BASE_URL")
LOGIN_USERNAME          = os.getenv("LOGIN_USERNAME")
LOGIN_PASSWORD          = os.getenv("LOGIN_PASSWORD")
LOGIN_USERNAME_INVALID  = os.getenv("LOGIN_USERNAME_INVALID")
LOGIN_PASSWORD_INVALID  = os.getenv("LOGIN_PASSWORD_INVALID")

# Global timeouts (ms)
DEFAULT_TIMEOUT = 10000
TOAST_TIMEOUT   = 5000
