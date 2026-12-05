#!/usr/bin/python3
"""Demonstrate basic authentication, JWT and role-based authorization."""
import os
import secrets
from flask import Flask, jsonify, request
from flask_httpauth import HTTPBasicAuth
from flask_jwt_extended import (
    JWTManager, create_access_token, get_jwt, jwt_required
)
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = (
    os.environ.get("JWT_SECRET_KEY") or secrets.token_hex(32)
)
auth = HTTPBasicAuth()
jwt = JWTManager(app)

users = {
    "user1": {
        "username": "user1",
        "password": generate_password_hash("password"),
        "role": "user"
    },
    "admin1": {
        "username": "admin1",
        "password": generate_password_hash("password"),
        "role": "admin"
    }
}


def valid_credentials(username, password):
    """Verify a username and password against the stored hash."""
    if not isinstance(username, str) or not isinstance(password, str):
        return False
    user = users.get(username)
    return user is not None and check_password_hash(
        user["password"], password
    )


@auth.verify_password
def verify_password(username, password):
    """Authenticate users with HTTP Basic credentials."""
    if valid_credentials(username, password):
        return username
    return None


@auth.error_handler
def basic_error(status):
    """Return a consistent basic authentication error."""
    return jsonify({"error": "Unauthorized"}), 401


@app.route("/basic-protected")
@auth.login_required
def basic_protected():
    """Return a message to authenticated basic users."""
    return "Basic Auth: Access Granted"


@app.route("/login", methods=["POST"])
def login():
    """Issue a JWT for valid credentials."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid credentials"}), 401
    username = data.get("username")
    if not valid_credentials(username, data.get("password")):
        return jsonify({"error": "Invalid credentials"}), 401
    token = create_access_token(
        identity=username, additional_claims={"role": users[username]["role"]}
    )
    return jsonify({"access_token": token})


@app.route("/jwt-protected")
@jwt_required()
def jwt_protected():
    """Return a message to authenticated JWT users."""
    return "JWT Auth: Access Granted"


@app.route("/admin-only")
@jwt_required()
def admin_only():
    """Allow access only to users with the admin role."""
    if get_jwt().get("role") != "admin":
        return jsonify({"error": "Admin access required"}), 403
    return "Admin Access: Granted"


@jwt.unauthorized_loader
def handle_unauthorized_error(error):
    """Handle missing authentication tokens."""
    return jsonify({"error": "Missing or invalid token"}), 401


@jwt.invalid_token_loader
def handle_invalid_token_error(error):
    """Handle invalid or malformed tokens."""
    return jsonify({"error": "Invalid token"}), 401


@jwt.expired_token_loader
def handle_expired_token_error(header, payload):
    """Handle expired tokens."""
    return jsonify({"error": "Token has expired"}), 401


@jwt.revoked_token_loader
def handle_revoked_token_error(header, payload):
    """Handle revoked tokens."""
    return jsonify({"error": "Token has been revoked"}), 401


@jwt.needs_fresh_token_loader
def handle_needs_fresh_token_error(header, payload):
    """Handle tokens that are not fresh."""
    return jsonify({"error": "Fresh token required"}), 401


@jwt.token_verification_failed_loader
def handle_verification_error(header, payload):
    """Handle failed token verification."""
    return jsonify({"error": "Invalid token"}), 401


if __name__ == "__main__":
    app.run()
