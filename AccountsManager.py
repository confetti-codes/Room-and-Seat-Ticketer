from pathlib import Path
from Account import Account

#add some checks

class AccountsManager:
    def __init__(self):
        self.accounts = {}
        self.active_name = None

    def load_accounts(self):
        for file in Path.cwd().glob("Accounts/*.json"):
            name = file.stem
            self.accounts[name] = Account.load(name)

    def account_exists(self, name):
        return name in self.accounts or Path(f"Accounts/{name}.json").exists()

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
    
    def delete_account(self):
        if self.active_name is None:
            raise ValueError("No active account to delete, switch to an account first")

        if not self.accounts[self.active_name].validatePasswordHandler():
            raise ValueError("Account deletion cancelled: incorrect password")
        
        confirmation = input(f"Are you sure you want to delete the account '{self.active_name}'? This action cannot be undone. (y/n): ").strip().lower()
        if confirmation != 'y':
            if confirmation != 'n':
                raise ValueError("Invalid input. Please enter 'y' or 'n'.")
            print("Account deletion cancelled")
            return

        name = self.active_name
        del self.accounts[name]
        Path(f"Accounts/{name}.json").unlink(missing_ok=True)
        self.active_name = None
        print(f"Account '{name}' deleted successfully.")