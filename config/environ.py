import os
from flask import Flask, render_template, request, Blueprint
"""
Make a .env file and add variables below
DEBUG_MODE
BASE_DOMAIN
"""





BASE_DOMAIN = os.environ.get("BASE_DOMAIN")
"""The base domain for the makeymakey server"""
DEBUG_MODE = os.environ.get("DEBUG_MODE")
"""Sets the server into a debug_mode"""