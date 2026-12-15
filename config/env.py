# ABOUTME: Environment configuration loaded from .env file or OS variables.
# ABOUTME: Import these constants instead of hardcoding values in tests.

import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL: str = os.getenv("BASE_URL", "https://eventhub.rahulshettyacademy.com")
HEADLESS: bool = os.getenv("HEADLESS", "true").lower() == "true"
SLOW_MO: int = int(os.getenv("SLOW_MO", "0"))
TEST_USER_EMAIL: str = os.getenv("TEST_USER_EMAIL", "")
TEST_USER_PASSWORD: str = os.getenv("TEST_USER_PASSWORD", "")
