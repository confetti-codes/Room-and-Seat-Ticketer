import hashlib
import os


class PasswordHandler:
    def __init__(self, hashBytes):
        self.__hash = hashBytes

    @classmethod
    def create(cls, plainPassword):
        salt = os.urandom(16)
        return cls(salt + cls.__derive(plainPassword, salt))

    @classmethod
    def fromHex(cls, hexString):
        return cls(bytes.fromhex(hexString))

    @staticmethod
    def __derive(plainPassword, salt):
        return hashlib.pbkdf2_hmac("sha256", plainPassword.encode(), salt, 600_000)

    def check(self, plainPassword):
        salt = self.__hash[:16]
        return self.__derive(plainPassword, salt) == self.__hash[16:]

    def toHex(self):
        return self.__hash.hex()