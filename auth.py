from flask import Blueprint, request, jsonify
from flask_bcrypt import Bcrypt

auth = Blueprint("auth", __name__)
bcrypt = Bcrypt()

# fake database (later MongoDB)
users = {}


@auth.route("/signup", methods=["POST"])
def signup():

    data = request.json

    username = data["username"]
    password = data["password"]

    if username in users:
        return jsonify({"message": "User already exists"}), 400

    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

    users[username] = hashed_password

    return jsonify({"message": "Signup successful"})


@auth.route("/login", methods=["POST"])
def login():

    data = request.json

    username = data["username"]
    password = data["password"]

    if username not in users:
        return jsonify({"message": "User not found"}), 404

    if bcrypt.check_password_hash(users[username], password):
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid password"}), 401