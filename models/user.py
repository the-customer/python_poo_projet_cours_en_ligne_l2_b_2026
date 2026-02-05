from tinydb import Query
from database.db import db
class User:
    def __init__(self, name, email, password, role):
        self.name = name
        self.email = email
        self.password = password
        self.role = role
    
    def save(self):
        """Enregistre l'utilisateur dans la base de donnee"""
        user_table = db.table("users")
        user_table.insert({
            "name": self.name,
            "email": self.email,
            "password": self.password,
            "role": self.role
        })
    @staticmethod
    def findByEmail(email):
        """Rechercher un utilisateur par son email"""
        user_table = db.table("users")
        UserQuery = Query()
        return user_table.get(UserQuery.email == email)

