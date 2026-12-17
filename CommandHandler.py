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

            #add clear console-clear command
            #add help command
        }

#add additional checks

    def execute(self, args):
        if not args:
            return

        command = self.commands.get(args[0].casefold())
        if command is None:
            print("Error: invalid command")
            return

        try:
            return command(args)
        except Exception as e:
            print(f"Error: {e}")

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
        if len(args) != 5:
            raise ValueError(
                "Usage: account-create <name> <rooms> <rows> <seats>"
            )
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