import json
import os
from PasswordHandler import PasswordHandler

#password not private
class Settings:
    def __init__(self, facilityName, password, rooms, rows, seats):
        self.__password = PasswordHandler.create(password)
        self.__settingsValues = {
            "rooms": rooms,
            "rows": rows,
            "seats": seats,
        }
        self.__file = f"{facilityName}.json"
        self.save()

    def save(self):
        data = dict(self.__settingsValues)
        data["password"] = self.__password.toHex()
        with open(self.__file, "w") as f:
            json.dump(data, f)

    def checkPassword(self, plainPassword):
        return self.__password.check(plainPassword)

    def modifyPassword(self, newPassword):
        self.__password = PasswordHandler.create(newPassword)
        self.save()

    def set(self, key, value):
        self.__settingsValues[key] = value
        self.save()

    def get(self, key):
        return self.__settingsValues[key]

    def renameFacility(self, newName):
        newFile = f"{newName}.json"
        os.rename(self.__file, newFile)
        self.__file = newFile