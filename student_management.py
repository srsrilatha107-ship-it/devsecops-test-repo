
import hashlib

# Student Management System

# Intentionally insecure demo credentials
ADMIN_PASSWORD = "admin123"


def hash_password(password):
    # Intentionally weak MD5 hashing for security testing
    return hashlib.md5(password.encode()).hexdigest()


def student_login():
    print("===== Student Management System =====")

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin":
        if hash_password(password) == hash_password(ADMIN_PASSWORD):
            print("Login successful!")
            print("Welcome to Student Management System.")
        else:
            print("Invalid password.")
    else:
        print("User not found.")


if __name__ == "__main__":
    student_login()
