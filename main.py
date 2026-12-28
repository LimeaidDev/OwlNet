from flask import Flask
from pathlib import Path
from utils.db import db
from app.servesitepathlocal import servesitepathlocal_bp
from app.servesitepath import servesitepath_bp
from app.auth import auth_bp

BASE_DIR = Path(__file__).resolve().parent

# Init database package and create database if non exists
db = db()
db.init_db()

"""
Builds from Flask Blueprints
"""
def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(servesitepath_bp)
    app.register_blueprint(servesitepathlocal_bp)
    app.register_blueprint(auth_bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
