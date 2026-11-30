from Settings import Settings

class SettingsMain (Settings):

    def validatePasswordHandler(self, maxtries=3):
        for tries_left in range(maxtries, 0, -1):
            password = input("Password: ")

            if self.checkPassword(password):
                print("Access Granted")
                return True

            print(f"Wrong password: {tries_left - 1} tries left")

        print("Access Denied")
        return False

    def modifyPasswordHandler (self):
        if not self.validatePasswordHandler():
            print("Password not set")
            return False

        newPassword = input("New Password: ")

        #add checkers
        if not newPassword:
            print("Password not set")
            return False

        self.modifyPassword(newPassword)
        print("Password set")
        return True

    def modifyFacilityStructure(self):
        if not self.validatePasswordHandler():
            return False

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

        self.set("rooms", rooms)
        self.set("rows", rows)
        self.set("seats", seats)
        print("New structure set")
        return True

    def modifyFacilityNameHandler (self):
        if not self.validatePasswordHandler():
            return False

        newName = input ("New name:")

        if not newName:
            print("Empty names are not allowed")
            return False

        try:
            self.renameFacility(newName)
        except (FileNotFoundError, FileExistsError, OSError) as error:
            print(f"Could not rename facility: {error}")
            return False
        
        print ("New facility name set")
        return True