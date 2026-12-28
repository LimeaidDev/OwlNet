import os
from dotenv import load_dotenv

load_dotenv()

"""
Make a .env file and add variables below
DEBUG_MODE
BASE_DOMAIN
"""

BASE_DOMAIN = os.environ.get("BASE_DOMAIN")
"""The base domain for the OwlNet server"""
DEBUG_MODE = os.environ.get("DEBUG_MODE")
"""Sets the server into a debug_mode"""
