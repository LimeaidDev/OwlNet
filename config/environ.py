import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, Blueprint
"""
Make a env file and add variables below
DEBUG_MODE
BASE_DOMAIN
"""




BASE_DOMAIN = str(os.getenv("BASE_DOMAIN"))
"""The base domain for the PopBox server"""
DEBUG_MODE = str(os.getenv("DEBUG_MODE"))
"""Sets the server into a debug_mode"""