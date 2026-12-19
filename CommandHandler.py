import os

class CommandHandler:
    def __init__(self, manager):
        self.manager = manager
        self.commands = {
            "ticket-add": lambda args: self.active_account().addTicketCommand(args),
            "ticket-auto": lambda args: self.active_account().autoTicketCommand(args),
            "ticket-remove": lambda args: self.active_account().removeTicketCommand(args),
            "tickets-list": lambda _args: self.active_account().listTicketsCommand(),
            "seats-available": lambda _args: self.active_account().listAvailableSeatsCommand(),
            "tickets-clear": lambda _args: self.active_account().clearAllTicketsCommand(),

            "settings-password": lambda _args: self.active_account().modifyPasswordHandler(),
            "settings-all": lambda _args: self.active_account().modifyAll(),
            "settings-rooms": lambda _args: self.active_account().modifyRoomsHandler(),
            "settings-rows": lambda _args: self.active_account().modifyRowsHandler(),
            "settings-seats": lambda _args: self.active_account().modifySeatsHandler(),
            "settings-name": lambda _args: self.renameFacility(),
            "settings-view": lambda _args: self.active_account().viewSettings(),

            "account-switch": self.switch_account,
            "accounts-list": self.list_accounts,
            "account-create": self.create_account,
            "account-delete": self.delete_account,
            
            "console-clear": lambda _args: self.clearConsole(),

            "help": lambda _args: self.print_help(),
        }
        self.argument_counts = {
            "ticket-add": 4,
            "ticket-auto": 1,
            "ticket-remove": 4,
            "tickets-list": 0,
            "seats-available": 0,
            "tickets-clear": 0,
            "settings-password": 0,
            "settings-all": 0,
            "settings-rooms": 0,
            "settings-rows": 0,
            "settings-seats": 0,
            "settings-name": 0,
            "settings-view": 0,
            "account-switch": 1,
            "accounts-list": 0,
            "account-create": 4,
            "account-delete": 0,
            "console-clear": 0,
            "help": 0,
        }

    def execute(self, args):
        if not args:
            return

        name = args[0].casefold()
        command = self.commands.get(name)
        if command is None:
            print("Error: invalid command")
            print("Type 'help' for a list of commands")
            return

        expected = self.argument_counts[name]
        provided = len(args) - 1

        try:
            if provided < expected:
                raise ValueError("Command lacks arguments; type 'help' for usage information")
            if provided > expected:
                raise ValueError("Command does not take extra arguments; type 'help' for usage information")

            return command(args)
        except Exception as e:
            print(f"Error: {e}")
            print("Command may have invalid arguments; type 'help' for usage information")
            
    def clearConsole(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def renameFacility(self):
        if self.manager.active_name is None:
            print("Create or switch to an account first")
            return None

        oldName = self.manager.active_name
        newName = self.active_account().modifyFacilityNameHandler()
        
        if newName is False:
            return None

        self.manager.active_name = newName
        for name in self.manager.accounts:
            if name == oldName:
                self.manager.accounts[newName] = self.manager.accounts.pop(oldName)
                break

    def active_account(self):
        if self.manager.active_name is None:
            print("Create or switch to an account first")
            return None
        return self.manager.accounts[self.manager.active_name]

    def switch_account(self, args):
        return self.manager.switch_account(args[1])

    def list_accounts(self, _args):
        print("\n".join(self.manager.list_accounts()))

    def create_account(self, args):
        
        name = args[1]
        if self.manager.account_exists(name):
            raise ValueError(f"Account '{name}' already exists")
        
        try:
            rooms, rows, seats = map(int, args[2:])
        except ValueError as error:
            raise ValueError("Rooms, rows, and seats must be whole numbers") from error

        if min(rooms, rows, seats) <= 0:
            raise ValueError("Rooms, rows, and seats must be greater than zero")

        password = input("New account password: ").strip()
        if not password:
            raise ValueError("Password cannot be empty")

        self.manager.create_account(name, password, rooms, rows, seats)
        print(f"Account '{name}' created and selected")
        
    def print_help(self):
        try:
            with open("Help.txt", "r") as help_file:
                print(help_file.read())
        except FileNotFoundError:
            print("Help file not found.")
            
    def delete_account(self, _args):
        self.manager.delete_account()