from config.environ import *
from flask import Flask, render_template, request, Blueprint, render_template_string

# Make a env file and add variables you see here

servesitepathlocal_bp = Blueprint('servesitepathlocal', __name__)

if DEBUG_MODE == "local_test".lower():
    @servesitepathlocal_bp.route('/site/<username>/', defaults={"filepath": "index.html"})
    @servesitepathlocal_bp.route("/site/<username>/<path:filepath>")
    def serve_site_path_local(username, filepath):
        return render_template_string(f"""
        still in progress ): <br>
        Viewing: {username} <br>
        Filepath: {filepath}
        """)

    @servesitepathlocal_bp.route('/')
    def serve_site_path_local_index():
        return "still in progress :)"
