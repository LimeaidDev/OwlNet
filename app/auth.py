from config import *
from flask import Flask, render_template, request, Blueprint

auth_bp = Blueprint('auth')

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

