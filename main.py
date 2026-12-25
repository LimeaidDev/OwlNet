from flask import Flask
from pathlib import Path
from app.routes import *
from app.routes.servesitepath import servesitepath_bp
from app.routes.servesitepathlocal import servesitepathlocal_bp

BASE_DIR = Path(__file__).resolve().parent

"""
Builds from Flask Blueprints
"""
def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(servesitepath_bp)
    app.register_blueprint(servesitepathlocal_bp)

    return app



if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
