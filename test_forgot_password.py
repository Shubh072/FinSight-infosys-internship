from auth.forgot_password import request_password_reset
from auth.reset_password import reset_password
from auth.login import LoginService
from auth.session import Session

# ══════════════════════════════════════════════════════════
#  Phase 3 – Forgot Password + Reset Password Test
# ══════════════════════════════════════════════════════════

EMAIL = "gayakwadshubh@gmail.com"
OLD_PASSWORD = "Info@123"
NEW_PASSWORD = "Info@1234"

# ── Test 1: Verify current login works ──
print("=" * 55)
print("Test 1: Verify current login works")
print("=" * 55)
success, message = LoginService.login(EMAIL, OLD_PASSWORD)
print(f"  Login with old password: success={success}, message={message}")
Session.logout()
print()

# ── Test 2: Request password reset (sends email) ──
print("=" * 55)
print("Test 2: Request password reset (sends email)")
print("=" * 55)
result = request_password_reset(EMAIL)
print(f"  Result: {result}")
token = result.get("token")
print(f"  Token: {token}")
print()

if not token:
    print("  ERROR: No token returned – cannot continue.")
    exit(1)

# ── Test 3: Reset password with token ──
print("=" * 55)
print("Test 3: Reset password with token")
print("=" * 55)
result = reset_password(token, NEW_PASSWORD)
print(f"  Result: {result}")
print()

# ── Test 4: Try reusing the same token (should fail) ──
print("=" * 55)
print("Test 4: Reuse same token (should fail)")
print("=" * 55)
result = reset_password(token, "AnotherPass@1")
print(f"  Result: {result}")
print()

# ── Test 5: Login with NEW password ──
print("=" * 55)
print("Test 5: Login with NEW password")
print("=" * 55)
success, message = LoginService.login(EMAIL, NEW_PASSWORD)
print(f"  Login: success={success}, message={message}")
Session.logout()
print()

# ── Test 6: Login with OLD password (should fail) ──
print("=" * 55)
print("Test 6: Login with OLD password (should fail)")
print("=" * 55)
success, message = LoginService.login(EMAIL, OLD_PASSWORD)
print(f"  Login: success={success}, message={message}")
print()

# ── Test 7: Request reset for non-existent email ──
print("=" * 55)
print("Test 7: Request reset for unknown email")
print("=" * 55)
result = request_password_reset("nobody@gmail.com")
print(f"  Result: {result}")
print()

# ── Test 8: Use invalid/fake token ──
print("=" * 55)
print("Test 8: Use invalid/fake token")
print("=" * 55)
result = reset_password("FAKE_TOKEN_12345", "DoesNotMatter@1")
print(f"  Result: {result}")
print()

# ── Cleanup: Reset password back to original ──
print("=" * 55)
print("Cleanup: Reset password back to original")
print("=" * 55)
result = request_password_reset(EMAIL)
token2 = result.get("token")
if token2:
    result = reset_password(token2, OLD_PASSWORD)
    print(f"  Restored: {result}")
    success, message = LoginService.login(EMAIL, OLD_PASSWORD)
    print(f"  Login with original password: success={success}, message={message}")
print()

print("=" * 55)
print("  ALL PHASE 3 TESTS COMPLETE")
print("=" * 55)
