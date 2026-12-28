from config.environ import *
from flask import Flask, render_template, request, Blueprint

servesitepath_bp = Blueprint('servesitepath', __name__)

# -- Production Service --
if DEBUG_MODE == "off".lower():
    @servesitepath_bp.route('/', defaults={'filepath': 'index.html'})
    @servesitepath_bp.route('/<filepath:path>')
    def serve_site_path(filepath):
        # Checks for subdomain
        if request.host.count(".") == 1:
            return ("still in progress ):")
        else:
            # Pulls username from subdomain
            username = request.host.split('.')[0]
            return username
