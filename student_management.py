
import os
import hashlib
import hmac

# Student Management System

def hash_password(password):
    # Use PBKDF2 with a random salt
    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000
    )

    return salt, password_hash


def verify_password(password, salt, stored_hash):
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000
    )

    return hmac.compare_digest(password_hash, stored_hash)


def student_login():
    print("===== Student Management System =====")

    username = input("Enter username: ")
    password = input("Enter password: ")

    admin_username = os.environ.get("ADMIN_USERNAME")
    admin_password = os.environ.get("ADMIN_PASSWORD")

    if not admin_username or not admin_password:
        print("Admin credentials are not configured.")
        return

    salt, stored_hash = hash_password(admin_password)

    if username == admin_username and verify_password(
        password, salt, stored_hash
    ):
        print("Login successful!")
        print("Welcome to Student Management System.")
    else:
        print("Invalid username or password.")


if __name__ == "__main__":
    student_login()
