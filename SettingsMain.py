from Settings import Settings
from functools import wraps

def requiresPassword(method):
    @wraps(method)
    def wrapper(self, *args, **kwargs):
        if not self.validatePasswordHandler():
            return False
        return method(self, *args, **kwargs)
    return wrapper

class SettingsMain (Settings):
    
    def validatePasswordHandler(self, maxtries=3):
        for tries_left in range(maxtries, 0, -1):
            password = input("Password: ").strip()

            if self.checkPassword(password):
                print("Access Granted")
                return True

            print(f"Wrong password: {tries_left - 1} tries left")

        print("Access Denied")
        return False

    @requiresPassword
    def modifyPasswordHandler (self):

        newPassword = input("New Password: ").strip()

        #add checkers
        if not newPassword:
            print("Password cannot be empty")
            return False

        if any(char.isspace() for char in newPassword):
            print("Password cannot contain spaces")
            return False

        self.modifyPassword(newPassword)
        print("Password set")
        return True

    @requiresPassword
    def modifyAll(self):
        print("Enter: <total rooms> <rows per room> <seats per row>")
        values = input("Modify: ").split()

        if len(values) != 3:
            print("Error: Enter exactly three numbers")
            return False

        try:
            rooms, rows, seats = map(int, values)
        except ValueError:
            print("Error: All three values must be whole numbers")
            return False

        if rooms <= 0 or rows <= 0 or seats <= 0:
            print("Error: All values must be greater than zero")
            return False

        self.setMany(rooms=rooms, rows=rows, seats=seats)
        print("New settings set")
        return True

    @requiresPassword
    def modifyRoomsHandler (self):
        try:
            rooms = int(input("New total rooms: ").strip())
        except ValueError:
            print("Error: Enter a whole number")
            return False

        if rooms <= 0:
            print("Error: Total rooms must be greater than zero")
            return False

        self.set("rooms", rooms)
        print ("New total rooms set")
        return True

    @requiresPassword
    def modifyRowsHandler (self):
        try:
            rows = int(input("New rows per room: ").strip())
        except ValueError:
            print("Error: Enter a whole number")
            return False

        if rows <= 0:
            print("Error: Rows per room must be greater than zero")
            return False

        self.set("rows", rows)
        print ("New rows per room set")
        return True

    @requiresPassword
    def modifySeatsHandler (self):
        try:
            seats = int(input("New seats per row: ").strip())
        except ValueError:
            print("Error: Enter a whole number")
            return False

        if seats <= 0:
            print("Error: Seats per row must be greater than zero")
            return False

        self.set("seats", seats)
        print ("New seats per row set")
        return True

    @requiresPassword
    def modifyFacilityNameHandler (self):
        newName = input ("New name:").strip()

        if not newName:
            print("Empty names are not allowed")
            return False
        if "/" in newName or "\\" in newName:
            print("Names containing / or \\ are not allowed")
            return False
        if " " in newName:
            print("Names containing spaces are not allowed")
            return False

        try:
            self.renameFacility(newName)
        except (FileNotFoundError, FileExistsError, OSError) as error:
            print(f"Could not rename facility: {error}")
            return False
        
        print ("New facility name set")
        return newName

    def viewSettings(self):
        print(f"Total Rooms: {self.get('rooms')}")
        print(f"Rows per Room: {self.get('rows')}")
        print(f"Seats per Row: {self.get('seats')}")