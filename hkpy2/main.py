import sys
import getpass
from auth import register_user, login_user, reset_password, delete_account

def get_password(prompt="Enter Password: "):
    """Safe password input - falls back to plain input if getpass fails on Windows."""
    try:
        pwd = getpass.getpass(prompt)
        # getpass on some Windows terminals returns empty string silently
        if pwd == '':
            print("[!] getpass failed, switching to visible input.")
            pwd = input(prompt)
        return pwd.strip()
    except Exception:
        return input(prompt).strip()

def print_header(title):
    print("\n" + "="*40)
    print(f"| {title.center(36)} |")
    print("="*40)

def register_menu():
    print_header("REGISTER NEW ACCOUNT")
    username = input("Enter Username: ").strip()
    email = input("Enter Email: ").strip()
    print("\n[*] Password Requirements:")
    print("    - At least 8 characters")
    print("    - At least one UPPERCASE letter")
    print("    - At least one digit (0-9)")
    print("    - At least one special character (!@#$% etc.)")
    print("    Example: MyPass@123\n")
    password = get_password("Enter Password: ")

    print("Security Question: What is your mother's maiden name or a memorable phrase?")
    recovery_answer = input("Answer: ").strip()

    success, message = register_user(username, email, password, recovery_answer)

    print("\n[+]" if success else "\n[-]", message)

def login_menu():
    print_header("USER LOGIN")
    identifier = input("Enter Username or Email: ").strip()
    password = get_password("Enter Password: ")

    success, message, username = login_user(identifier, password)

    if success:
        print(f"\n[+] {message}")
        logged_in_menu(username)
    else:
        print(f"\n[-] {message}")

def reset_password_menu():
    print_header("RESET PASSWORD")
    email = input("Enter your Email: ").strip()
    recovery_answer = input("Enter Security Answer: ").strip()
    new_password = get_password("Enter New Password: ")

    success, message = reset_password(email, recovery_answer, new_password)

    print("\n[+]" if success else "\n[-]", message)

def logged_in_menu(username):
    while True:
        print_header(f"DASHBOARD : {username}")
        print("1. View Profile")
        print("2. Delete Account")
        print("3. Logout")

        choice = input("\nSelect: ")

        if choice == '1':
            print(f"\n[*] Logged in as: {username}")

        elif choice == '2':
            confirm = input("Are you sure? (yes/no): ").lower()
            if confirm == 'yes':
                success, msg = delete_account(username)
                print(f"\n[+]" if success else "\n[-]", msg)
                if success:
                    break

        elif choice == '3':
            print("\n[*] Logged out successfully.")
            break

        else:
            print("\n[-] Invalid option.")

def main():
    while True:
        print_header("MAIN MENU")
        print("1. Register")
        print("2. Login")
        print("3. Reset Password")
        print("4. Exit")

        choice = input("\nSelect: ")

        if choice == '1':
            register_menu()
        elif choice == '2':
            login_menu()
        elif choice == '3':
            reset_password_menu()
        elif choice == '4':
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print("\n[-] Invalid choice.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted.")
        sys.exit(0)