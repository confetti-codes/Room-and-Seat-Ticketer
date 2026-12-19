from AccountsManager import AccountsManager
from CommandHandler import CommandHandler

manager = AccountsManager()
manager.load_accounts()
handler = CommandHandler(manager)

print("==========================\nRoom and Seat Ticketer\n==========================")

if len(manager.accounts) == 0:
    print("No accounts found. Please create a new account.")
    while True:
        name = input("Enter account name: ").strip()
        if not name:
            print("Error: Account name cannot be empty.")
            continue
        password = input("Enter account password: ").strip()
        if not password:
            print("Error: Password cannot be empty.")
            continue
        try:
            rooms = int(input("Enter number of rooms: "))
            rows = int(input("Enter number of rows: "))
            seats = int(input("Enter number of seats: "))
        except ValueError:
            print("Error: Rooms, rows, and seats must be integers.")
            continue
        try:
            manager.create_account(name, password, rooms, rows, seats)
            print(f"Account '{name}' created successfully.")
            print(" ")
            break
        except ValueError as e:
            print(f"Error: {e}")
            print(" ")

while True:
    prompt = "> " if manager.active_name is None else f"{manager.active_name}> "
    command = input(prompt)
    split_command = command.split(" ")

    if split_command[0].casefold() == "exit":
        break

    handler.execute(split_command)

    print(" ")