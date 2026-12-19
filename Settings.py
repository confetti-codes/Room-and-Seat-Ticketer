import json
import os
from PasswordHandler import PasswordHandler

class Settings:
    def __init__(self, facilityName, password, rooms, rows, seats):
        self.__password = PasswordHandler.create(password)
        self.__settingsValues = {
            "rooms": rooms,
            "rows": rows,
            "seats": seats,
        }
        try:
            self.__file = f"Accounts/{facilityName}.json"
            self.save()
        except Exception as e:
            print(f"Error initializing settings: {e}")
            return False
    
    def save(self):
        try:
            data = dict(self.__settingsValues)
            data["password"] = self.__password.toHex()
            with open(self.__file, "w") as f:
                json.dump(data, f)
        except Exception as e:
            print(f"Error saving settings: {e}")
            return False

    def checkPassword(self, plainPassword):
        return self.__password.check(plainPassword)

    def modifyPassword(self, newPassword):
        self.__password = PasswordHandler.create(newPassword)
        self.save()

    def set(self, key, value):
        self.__settingsValues[key] = value
        self.save()

    def setMany(self, **kwargs):
        for key, value in kwargs.items():
            self.__settingsValues[key] = value
        self.save()

    def get(self, key):
        return self.__settingsValues[key]

    def renameFacility(self, newName):
        try:
            newFile = f"Accounts/{newName}.json"
            os.rename(self.__file, newFile)
            self.__file = newFile
        except OSError as e:
            print(f"Error renaming facility: {e}")
            return False

    @classmethod
    def load(cls, facilityName):
        try:
            file = f"Accounts/{facilityName}.json"
            with open(file) as f:
                data = json.load(f)

            settings = cls.__new__(cls)
            settings.__password = PasswordHandler.fromHex(data.pop("password"))
            settings.__settingsValues = data
            settings.__file = file
            return settings
        except FileNotFoundError:
            raise ValueError(f"Facility '{facilityName}' does not exist")
            return False