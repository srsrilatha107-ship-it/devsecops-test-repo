import subprocess
import hashlib
import pickle

# Example 1: Hardcoded password
password = "admin123"

# Example 2: Weak hashing algorithm
user_hash = hashlib.md5(password.encode()).hexdigest()

# Example 3: Unsafe command execution
def run_command(user_input):
    subprocess.call(user_input, shell=True)

# Example 4: Unsafe deserialization
def load_data(data):
    return pickle.loads(data)

print("Test application running")