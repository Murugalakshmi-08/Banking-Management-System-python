import os
import json
import hashlib

# File to store user data
DATA_FILE = "banking_data.json"

# Load or initialize data file
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w') as f:
        json.dump({}, f)


def load_data():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def create_account():
    data = load_data()
    print("\n--- Create Account ---")

    username = input("Enter a username: ").strip()

    if username in data:
        print("Username already exists.")
        return

    password = input("Enter a password: ").strip()
    hashed_password = hash_password(password)

    data[username] = {
        "password": hashed_password,
        "balance": 0.0
    }

    save_data(data)
    print("Account created successfully!")


def login():
    data = load_data()
    print("\n--- Login ---")

    username = input("Enter your username: ").strip()

    if username not in data:
        print("Username does not exist.")
        return None

    password = input("Enter your password: ").strip()

    if data[username]["password"] != hash_password(password):
        print("Incorrect password.")
        return None

    print("Login successful!")
    return username


def deposit(username):
    data = load_data()

    try:
        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        data[username]["balance"] += amount
        save_data(data)

        print("Deposit successful!")
        print("Balance:", data[username]["balance"])

    except ValueError:
        print("Invalid amount.")


def withdraw(username):
    data = load_data()

    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        if amount > data[username]["balance"]:
            print("Insufficient balance.")
            return

        data[username]["balance"] -= amount
        save_data(data)

        print("Withdrawal successful!")
        print("Balance:", data[username]["balance"])

    except ValueError:
        print("Invalid amount.")


def check_balance(username):
    data = load_data()
    print("Current balance:", data[username]["balance"])


def main():
    while True:
        print("\nWelcome to the Banking System")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_account()

        elif choice == "2":
            username = login()

            if username:
                while True:
                    print("\n--- Account Menu ---")
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Check Balance")
                    print("4. Logout")

                    action = input("Enter your choice: ")

                    if action == "1":
                        deposit(username)

                    elif action == "2":
                        withdraw(username)

                    elif action == "3":
                        check_balance(username)

                    elif action == "4":
                        print("Logging out...")
                        break

                    else:
                        print("Invalid choice.")

        elif choice == "3":
            print("Thank you for using the Banking System. Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()