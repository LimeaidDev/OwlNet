from flask import Flask, render_template, request, Blueprint
from config.environ import *
from utils import Users

auth_bp = Blueprint('auth', __name__)

users = Users()

# -- Authentication Pages --

@auth_bp.route('/login')
def login():
    return render_template("login.html")

@auth_bp.route('/signup')
def signup():
    return render_template("signup.html")

# -- Authentication API --
@auth_bp.route('/api/login')
def loginapi():
    data = request.get_json(silent=True)
    if data is None:
        return {'error': 'No data provided'}, 400

    username = data.get("username")
    password = data.get("password")
    token, created_at, expires_at = Users.authenticate_user(username=username, password=password)
    return token

@auth_bp.route('/api/signup')
def signupapi():
    data = request.get_json(silent=True)
    if data is None:
        return {'error': 'No data provided'}, 400

    username = data.get("username")
    password = data.get("password")

    return None

