import json
import os

DB_FILENAME = "users.json"

def load_users():
    """Load users from the JSON file."""
    if not os.path.exists(DB_FILENAME):
        return {}
    
    try:
        with open(DB_FILENAME, 'r', encoding='utf-8') as file:
            content = file.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except json.JSONDecodeError:
        return {}
    except Exception as e:
        print(f"Error loading data: {e}")
        return {}

def save_users(users):
    """Save users to the JSON file."""
    try:
        with open(DB_FILENAME, 'w', encoding='utf-8') as file:
            json.dump(users, file, indent=4)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False