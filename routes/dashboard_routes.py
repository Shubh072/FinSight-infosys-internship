from flask import Blueprint, render_template, request, jsonify
from auth.session import validate_session
from models.user import get_user_by_id, update_user

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
def dashboard_page():
    """Serve the dashboard page."""
    return render_template("dashboard.html")


@dashboard_bp.route("/api/profile/<int:user_id>", methods=["GET"])
def api_get_profile(user_id):
    """Get user profile data."""
    user = get_user_by_id(user_id)
    if user:
        user.pop("password", None)
        return jsonify({"success": True, "user": user})
    return jsonify({"success": False, "message": "User not found."}), 404


@dashboard_bp.route("/api/profile/<int:user_id>", methods=["PUT"])
def api_update_profile(user_id):
    """Update user profile."""
    data = request.get_json()
    success = update_user(user_id, **data)
    if success:
        return jsonify({"success": True, "message": "Profile updated."})
    return jsonify({"success": False, "message": "No valid fields to update."}), 400
