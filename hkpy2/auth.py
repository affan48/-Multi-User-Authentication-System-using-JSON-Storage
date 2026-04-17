import hashlib
import re
from storage import load_users, save_users

def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None

def is_strong_password(password):
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"\d", password):
        return False, "Password must contain at least one digit."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain at least one special character."
    return True, "Strong password."

def register_user(username, email, password, recovery_answer):
    users = load_users()

    username = username.strip()
    email = email.strip()

    # Check duplicates
    for user_id, user_data in users.items():
        if user_id.lower() == username.lower():
            return False, "Username already exists."
        if user_data['email'].lower() == email.lower():
            return False, "Email already registered."

    if not is_valid_email(email):
        return False, "Invalid email format."

    is_strong, msg = is_strong_password(password)
    if not is_strong:
        return False, msg

    role = "Admin" if not users else "User"

    users[username] = {
        "email": email,
        "password": hash_password(password.strip()),
        "recovery_answer": hash_password(recovery_answer.strip().lower()),
        "role": role,
        "failed_attempts": 0,
        "locked": False
    }

    if save_users(users):
        return True, "Registration successful!"
    return False, "Failed to save user data."

def login_user(identifier, password):
    users = load_users()
    identifier = identifier.strip()
    password = password.strip()

    target_username = None

    for username, data in users.items():
        if username.lower() == identifier.lower() or data['email'].lower() == identifier.lower():
            target_username = username
            break

    if not target_username:
        return False, "Invalid username/email or password.", None

    user_data = users[target_username]

    if user_data.get('locked', False):
        return False, "Account is locked due to too many failed attempts.", None

    if user_data['password'] == hash_password(password):
        user_data['failed_attempts'] = 0
        save_users(users)
        return True, f"Login successful! Welcome, {target_username} ({user_data.get('role', 'User')}).", target_username
    else:
        user_data['failed_attempts'] += 1

        if user_data['failed_attempts'] >= 3:
            user_data['locked'] = True
            save_users(users)
            return False, "Account locked due to 3 failed login attempts.", None

        save_users(users)
        return False, "Invalid username/email or password.", None

def reset_password(email, recovery_answer, new_password):
    users = load_users()

    email = email.strip()
    recovery_answer = recovery_answer.strip()
    new_password = new_password.strip()

    target_username = None

    for username, data in users.items():
        if data['email'].lower() == email.lower():
            target_username = username
            break

    if not target_username:
        return False, "Email not found."

    user_data = users[target_username]

    if user_data['recovery_answer'] == hash_password(recovery_answer.lower()):
        is_strong, msg = is_strong_password(new_password)
        if not is_strong:
            return False, msg

        user_data['password'] = hash_password(new_password)
        user_data['locked'] = False
        user_data['failed_attempts'] = 0

        save_users(users)
        return True, "Password reset successful. Account unlocked."

    return False, "Incorrect recovery answer."

def delete_account(username):
    users = load_users()

    if username in users:
        del users[username]
        save_users(users)
        return True, "Account deleted successfully."

    return False, "Account not found."