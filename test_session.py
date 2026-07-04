from auth.login import LoginService
from auth.session import Session

# ── Before login ──
print("=== Before Login ===")
print(f"Is logged in: {Session.is_logged_in()}")
print(f"Current user: {Session.get_user()}")
print()

# ── Login with correct credentials ──
print("=== Login ===")
success, message = LoginService.login(
    "gayakwadshubh@gmail.com",
    "Info@123"
)
print(f"Success: {success}")
print(f"Message: {message}")
print()

# ── After login ──
print("=== After Login ===")
print(f"Is logged in: {Session.is_logged_in()}")
print(f"Current user: {Session.get_user()}")
print()

# ── Logout ──
print("=== Logout ===")
Session.logout()
print(f"Is logged in: {Session.is_logged_in()}")
print(f"Current user: {Session.get_user()}")
