from AccountsManager import AccountsManager
from CommandHandler import CommandHandler

manager = AccountsManager()
manager.load_accounts()
handler = CommandHandler(manager)

if len(manager.accounts) == 0:
    print("No accounts found. Please create a new account.")
    while True:
        name = input("Enter account name: ")
        password = input("Enter account password: ")
        try:
            rooms = int(input("Enter number of rooms: "))
            rows = int(input("Enter number of rows: "))
            seats = int(input("Enter number of seats: "))
        except ValueError:
            print("Error: Rooms, rows, and seats must be integers.")
            continue
        try:
            manager.create_account(name, password, rooms, rows, seats)
            manager.switch_account(name)
            print(f"Account '{name}' created successfully.")
            break
        except ValueError as e:
            print(f"Error: {e}")

    while True:
        prompt = "> " if manager.active_name is None else f"{manager.active_name}> "
        command = input(prompt)
        split_command = command.split(" ")

        if split_command[0].casefold() == "exit":
            break

        handler.execute(split_command)