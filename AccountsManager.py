from getpass import getpass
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

    def account_exists(self, name):
        return name in self.accounts or Path(f"{name}.json").exists()

    def create_account(self, name, password, rooms, rows, seats):
        account = Account(name, password, rooms, rows, seats)
        self.accounts[name] = account
        self.active_name = name
        return account

    def list_accounts(self):
        return [
            f"{name} <" if name == self.active_name else name
            for name in sorted(self.accounts)
        ]

    def switch_account(self, name):
        if name not in self.accounts:
            raise ValueError(f"Unknown account: {name}")

        if self.active_name == name:
            raise ValueError(f"Already using account: {name}")
        
        if not self.accounts[name].validatePasswordHandler():
            raise ValueError("Account not switched: incorrect password")

        self.active_name = name
        return self.accounts[name]