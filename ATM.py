import os

ACCOUNTS_FILE = 'additional_files/accounts.txt'

def load_accounts() -> dict:
    """ Reads user accounts from a text file into a dictionary """
    accounts: dict = {}

    os.makedirs(os.path.dirname(ACCOUNTS_FILE), exist_ok=True)

    if not os.path.exists(ACCOUNTS_FILE):
        with open(ACCOUNTS_FILE, 'w') as file:
            # Format I use: username, user_id, pin, balance
            file.write(f"Jose Arcadio Buendia,001,1001,100.00\n")
            file.write(f"Ursula Iguaran,002,0110,122.00\n")
            file.write(f"Aureliano Buendia,003,3225,450.00\n")
            file.write(f"Melquiades,100,3301,1000.00\n")
    with open(ACCOUNTS_FILE, 'r') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            username, user_id, pin, balance = line.split(',')
            accounts[username] = {
                "id": user_id,
                "pin": pin,
                "balance": float(balance)
            }
    return accounts

def save_accounts(accounts: dict) -> None:
    """ Saves the current dictionary back into a text file """
    with open(ACCOUNTS_FILE, 'w') as file:
        for username, data in accounts.items():
            file.write(f"{username},{data['id']},{data['pin']},{data['balance']:.2f}\n")

def menu(username: str, accounts: dict) -> None:
    """ Handles the main menu for ATM after user logs in """
    user_data = accounts[username]

    while True:
        try:
            print("\n" + "=" * 8 + " ATM MENU " + "=" * 8)
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Logout & Exit")
            print("=" * 26)

            choice = input("Select an option (1-4): ").strip()

            if choice.lower() in ('q','quit','exit'):
                print("\nThank you for using ATM.")
                return
            if choice == "1":
                print(f"Current balance: {user_data['balance']}$")
            elif choice == "2":
                while True:
                    try:
                        amount = float(input("Enter deposit amount: "))
                        if amount <= 0:
                            print("[Error] Amount must be greater than zero.")
                            continue
                        break
                    except ValueError as err:
                        print(f"[Error] {err}. Input has to be a float number.")
                user_data['balance'] += amount
                save_accounts(accounts) # To make sure text file gets updated and is sync with users
                print(f"Successfully deposited {amount}$ New Balance: {user_data['balance']}")
            elif choice == "3":
                while True:
                    try:
                        amount = float(input("Enter withdrawal amount: "))
                        if amount <= 0:
                            print("[Error] Amount must be strictly greater than zero.")
                        elif amount > user_data['balance']:
                            print("[Error] Amount cannot be greater than balance.")
                        else:
                            user_data['balance'] -= amount
                            save_accounts(accounts)
                            print(f"Successfully withdrew {amount}$ New Balance: {user_data['balance']}")
                            break
                    except ValueError as err:
                        print(f"[Error] {err}. Invalid input. Try again.")
                    except (KeyboardInterrupt, EOFError):
                        print("\nSession interrupted. Securing account and exiting...")
                        return
            elif choice == "4":
                print("\nThank you for using ATM.")
                return
            else:
                print("[Error] Invalid option. Option has to be between 1-4 range.")
        except (KeyboardInterrupt, EOFError):
            print("\nSession interrupted. Securing account and exiting...")
            return

def main() -> None:
    """ Handles the initialization and secure user authentication """
    print(f"{'=' * 8} WELCOME TO ATM {'=' * 8 }")
    accounts = load_accounts()

    while True:
        try:
            username = input("\nEnter your username (q to quit): ")
            if username.lower() in ('q','quit','exit'):
                print("\nThank you for using ATM.")
                return
            if username not in accounts:
                print("[Error] Account not found.")
                continue

            pin = input("Enter 4-digit PIN: ").strip()
            if pin != accounts[username]['pin']:
                print("[Error] Incorrect PIN.")
                continue

            print(f"Successful login. Session Account: {username}")
            menu(username, accounts)
            return
        except (KeyboardInterrupt, EOFError):
            print("\nProgram interrupted. Exiting safely...")
            return

if __name__ == "__main__":
    main()