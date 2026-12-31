import uuid

from flask import Flask
from pathlib import Path
from utils.users import Users
from app.servesitepathlocal import servesitepathlocal_bp
from app.servesitepath import servesitepath_bp
from app.auth import auth_bp

BASE_DIR = Path(__file__).resolve().parent

env_file = BASE_DIR / ".env"

if not env_file.exists():
    print('No ".env" file found. Terminating server.')
    quit()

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
