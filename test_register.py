from auth.register import RegisterService

success, message = RegisterService.register(
    "Shubh",
    "shubh@gmail.com",
    "123456"
)

print(success)
print(message)
