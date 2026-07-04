"""
Lightweight Flask server to handle password-reset links from email.
Runs in a background thread alongside the CustomTkinter desktop app.

Endpoints:
  GET  /reset-password?token=xxx   →  Serves the reset-password HTML page
  POST /api/reset-password         →  Processes the password reset
"""
import os
import sys
from flask import Flask, request, jsonify, render_template

# Ensure project root is on sys.path so imports work from the thread
_project_root = os.path.dirname(os.path.abspath(__file__))
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

reset_app = Flask(
    __name__,
    template_folder=os.path.join(_project_root, "templates"),
    static_folder=os.path.join(_project_root, "static"),
)


@reset_app.route("/reset-password")
def reset_password_page():
    """Serve the reset-password page with the token from the URL."""
    token = request.args.get("token", "")
    return render_template("reset_password.html", token=token)


@reset_app.route("/api/reset-password", methods=["POST"])
def api_reset_password():
    """Handle the password reset form submission."""
    data = request.get_json()
    token = data.get("token", "").strip()
    new_password = data.get("password", "")

    if not token or not new_password:
        return jsonify({
            "success": False,
            "message": "Token and new password are required.",
        }), 400

    try:
        from auth.reset_password import reset_password
        result = reset_password(token, new_password)
        status = 200 if result["success"] else 400
        return jsonify(result), status
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500


@reset_app.route("/")
def index():
    """Simple landing page directing user back to the desktop app."""
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Equinox Financial</title>
    <style>
        body { font-family: 'Segoe UI', sans-serif; display: flex; align-items: center;
               justify-content: center; min-height: 100vh; margin: 0;
               background: #F8FAFC; color: #1E293B; text-align: center; }
        .card { background: white; border-radius: 16px; padding: 48px;
                box-shadow: 0 4px 20px rgba(0,0,0,0.08); max-width: 420px; }
        h1 { color: #2563EB; margin-bottom: 8px; }
        p { color: #64748B; font-size: 15px; line-height: 1.6; }
    </style>
    </head>
    <body>
    <div class="card">
        <h1>Equinox Financial</h1>
        <p>This is the password-reset server.<br>
        Please use the desktop application to log in.<br><br>
        If you clicked a reset link, the reset page should have opened automatically.</p>
    </div>
    </body>
    </html>
    """


def run_reset_server(port=5000):
    """Start the Flask reset server (called from a background thread)."""
    reset_app.run(host="127.0.0.1", port=port, debug=False, use_reloader=False)
