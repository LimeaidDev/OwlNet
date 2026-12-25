from config.environ import *
from flask import Flask, render_template, request, Blueprint

# Make a .env file and add variables you see here

servesitepathlocal_bp = Blueprint('servesitepathlocal', __name__)

if DEBUG_MODE == "local_test".lower():
    @servesitepathlocal_bp.route('/site/<username>/', defaults={"filepath": "index.html"})
    @servesitepathlocal_bp.route("/site/<username>/<path:filepath>")
    def serve_site_path_local(username):
        return ("still in progress ):")

