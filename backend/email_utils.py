def send_reset_email(email, token):
    print(f"Password reset link for {email}:")
    print(f"http://localhost:8000/reset-password/{token}")
