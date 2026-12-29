from flask import Flask, render_template, request, Blueprint
from config import *
from utils.users import users

auth_bp = Blueprint('auth')

users = users()

# -- Authentication Pages --

@auth_bp.route('/login')
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")
    users.authenticate_user(username="alice", password="")
    return render_template("login.html")

@auth_bp.route('/signup')
def signup():
    return render_template("signup.html")

# -- Authentication API --
@auth_bp.route('/api/login')
def loginapi():
    # TODO: At work, someone make this for me lol
    return "bleh"
