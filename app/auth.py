from flask import render_template, request, Blueprint, jsonify
from utils import Users
from utils.users import AccountAuthenticationError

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
@auth_bp.route('/api/v1/login')
def loginapi():
    data = request.get_json(silent=True)
    username = data.get("username")
    password = data.get("password")
    try:
        if data is None:
            return {'error': 'No data provided'}, 400

        token, created_at, expires_at = Users.authenticate_user(username=username, password=password)
        data = {
            "token": token,
            "created_at": created_at,
            "expires_at": expires_at
        }
        return jsonify(data)
    except AccountAuthenticationError:
        data = {
            "error": f"Could not create session for '{username}'"
        }
        return jsonify(data)
    except Exception as e:
        data = {
            "error": "An unknown error occurred"
        }
        return jsonify(data)


@auth_bp.route('/api/v1/signup')
def signupapi():
    data = request.get_json(silent=True)
    if data is None:
        return {'error': 'No data provided'}, 400

    username = data.get("username")
    password = data.get("password")
    Users.create_user()

    return None

