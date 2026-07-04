from flask import Blueprint, request, jsonify, render_template, redirect, url_for
from auth.login import LoginService
from auth.register import register_user
from auth.forgot_password import request_password_reset
from auth.reset_password import reset_password as do_reset_password
from auth.session import Session

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def login_page():
    """Serve the login page."""
    return render_template("index.html")


@auth_bp.route("/register")
def register_page():
    """Serve the registration page."""
    return render_template("register.html")


@auth_bp.route("/forgot-password")
def forgot_password_page():
    """Serve the forgot password page."""
    return render_template("forgot_password.html")


@auth_bp.route("/reset-password/<token>")
def reset_password_page(token):
    """Serve the reset password page with a valid token."""
    return render_template("reset_password.html", token=token)


# ── API Endpoints ──

@auth_bp.route("/api/login", methods=["POST"])
def api_login():
    """Handle login."""
    data = request.get_json()
    email = data.get("email", "").strip()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"success": False, "message": "Email and password are required."}), 400

    success, message = LoginService.login(email, password)
    result = {"success": success, "message": message}
    status = 200 if success else 401
    return jsonify(result), status


@auth_bp.route("/api/register", methods=["POST"])
def api_register():
    """Handle registration."""
    data = request.get_json()
    first_name = data.get("first_name", "").strip()
    last_name = data.get("last_name", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "")
    phone = data.get("phone")

    if not all([first_name, last_name, email, password]):
        return jsonify({"success": False, "message": "All fields are required."}), 400

    result = register_user(first_name, last_name, email, password, phone)
    status = 201 if result["success"] else 400
    return jsonify(result), status


@auth_bp.route("/api/forgot-password", methods=["POST"])
def api_forgot_password():
    """Handle forgot password request."""
    data = request.get_json()
    email = data.get("email", "").strip()

    if not email:
        return jsonify({"success": False, "message": "Email is required."}), 400

    result = request_password_reset(email)
    return jsonify(result), 200


@auth_bp.route("/api/reset-password", methods=["POST"])
def api_reset_password():
    """Handle password reset with token."""
    data = request.get_json()
    token = data.get("token", "").strip()
    new_password = data.get("password", "")

    if not token or not new_password:
        return jsonify({"success": False, "message": "Token and new password are required."}), 400

    result = do_reset_password(token, new_password)
    status = 200 if result["success"] else 400
    return jsonify(result), status


@auth_bp.route("/api/logout", methods=["POST"])
def api_logout():
    """Handle logout by destroying the session."""
    Session.logout()
    return jsonify({"success": True, "message": "Logged out."}), 200
