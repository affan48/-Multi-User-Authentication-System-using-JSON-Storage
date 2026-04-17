# 🔐 Multi-User Authentication System

A secure, CLI-based multi-user authentication system built in Python. Supports user registration, login, password reset, and account management — with password hashing and input validation.

---

## 📋 Features

- ✅ User Registration with email validation
- ✅ Secure login (by username **or** email)
- ✅ SHA-256 password hashing
- ✅ Strong password enforcement
- ✅ Security question for password recovery
- ✅ Account lockout after 3 failed login attempts
- ✅ Role-based access (first user becomes **Admin**, rest are **User**)
- ✅ Delete account functionality
- ✅ JSON-based persistent storage

---

## 📁 Project Structure

```
hkpy2/
│
├── main.py        # CLI interface and menu logic
├── auth.py        # Authentication logic (register, login, reset, delete)
├── storage.py     # JSON file read/write operations
├── users.json     # Auto-generated user database (created on first run)
└── README.md      # Project documentation
```

---

## ⚙️ Requirements

- Python **3.6+**
- No external libraries required (uses built-in modules only)

---

## 🚀 How to Run

```bash
python main.py
```

---

## 🔑 Password Requirements

When registering, your password **must** meet the following criteria:

| Requirement | Example |
|---|---|
| At least **8 characters** | `MyPass@123` |
| At least one **UPPERCASE** letter | `M` |
| At least one **digit** | `1`, `2`, `3` |
| At least one **special character** | `!@#$%^&*` |

✅ Valid example: `MyPass@123`

---

## 🗂️ Menu Options

```
========================================
|              MAIN MENU               |
========================================
1. Register       → Create a new account
2. Login          → Login with username or email
3. Reset Password → Recover account via security question
4. Exit           → Close the application
```

---

## 🛡️ Security Features

| Feature | Details |
|---|---|
| Password Hashing | SHA-256 (via `hashlib`) |
| Recovery Answer | Also stored as SHA-256 hash |
| Account Lockout | Locked after **3** failed login attempts |
| Input Sanitization | All inputs are stripped of whitespace |

---

## 👤 Role System

| Role | Condition |
|---|---|
| **Admin** | The **first** user to register |
| **User** | All subsequent registrations |

---

## 🔄 Password Reset Flow

1. Enter your registered **email**
2. Answer your **security question**
3. Enter a new **strong password**
4. Account is unlocked automatically if it was locked

---

## 💾 Data Storage

User data is stored locally in `users.json` in the following format:

```json
{
    "username": {
        "email": "user@example.com",
        "password": "<sha256_hash>",
        "recovery_answer": "<sha256_hash>",
        "role": "Admin",
        "failed_attempts": 0,
        "locked": false
    }
}
```

---

## 📌 Notes

- `users.json` is created automatically on the first registration.
- Deleting `users.json` resets all accounts (next registration becomes Admin).
- Passwords are **never stored in plain text**.

---

## 👨‍💻 Author

Built as part of an internship project — modular, clean, and beginner-friendly Python authentication system.
