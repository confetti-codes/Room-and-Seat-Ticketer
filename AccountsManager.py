from pathlib import Path
from Account import Account

#add some checks

class AccountsManager:
    def __init__(self):
        self.accounts = {}
        self.active_name = None

    def load_accounts(self):
        for file in Path.cwd().glob("*.json"):
            name = file.stem
            self.accounts[name] = Account.load(name)

    def create_account(self, name, password, rooms, rows, seats):
        if not name or name in self.accounts or Path(f"{name}.json").exists():
            raise ValueError("Account name is empty or already exists")

        account = Account(name, password, rooms, rows, seats)
        self.accounts[name] = account
        self.active_name = name
        return account

    def list_accounts(self):
        return sorted(self.accounts)

#One catch: CommandHandler.py currently holds a specific account instance.
#The simplest approach is to create a new CommandHandler 

    def switch_account(self, name):
        if name not in self.accounts:
            raise ValueError(f"Unknown account: {name}")

        self.active_name = name
        return self.accounts[name]