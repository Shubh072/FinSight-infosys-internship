from auth.login import LoginService

# ── Test 1: Correct credentials ──
print("=== Test 1: Correct credentials ===")
success, message = LoginService.login(
    "gayakwadshubh@gmail.com",
    "Info@123"
)
print(f"Success: {success}")
print(f"Message: {message}")
print()

# ── Test 2: Wrong password ──
print("=== Test 2: Wrong password ===")
success, message = LoginService.login(
    "gayakwadshubh@gmail.com",
    "wrongpassword"
)
print(f"Success: {success}")
print(f"Message: {message}")
print()

# ── Test 3: Unknown email ──
print("=== Test 3: Unknown email ===")
success, message = LoginService.login(
    "abc@gmail.com",
    "123456"
)
print(f"Success: {success}")
print(f"Message: {message}")
