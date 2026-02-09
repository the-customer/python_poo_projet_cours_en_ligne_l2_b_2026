from tinydb import Query
from database.db import db
class User:
    def __init__(self, name: str, email: str, password:str, role:str) -> None:
        self._name = name
        self._email = email
        self._password = password
        self._role = role
    
    
    # def getName(self):
    #     return self._name
    # Creer un getter ou accesseur
    @property
    def name(self) -> str:
        return self._name
    # Creer un setter ou mutateur
    # def setName(self,name:str) -> None:
    #     self._name = name
    @name.setter
    def name(self,name:str) -> None:
        self._name = name
    @property
    def email(self) -> str:
        return self._email
    @email.setter
    def email(self,email:str)->None:
        self._email = email
    @property
    def password(self)->str:
        return self._password
    @password.setter
    def password(self,password: str)->None:
        self._password = password
        
    @property
    def role(self)->str:
        return self._role
    @role.setter
    def role(self,role: str)->None:
        self._role = role
    def save(self):
        """Enregistre l'utilisateur dans la base de donnee"""
        user_table = db.table("users")
        user_table.insert({
            "name": self._name,
            "email": self._email,
            "password": self._password,
            "role": self._role
        })
    @staticmethod
    def findByEmail(email):
        """Rechercher un utilisateur par son email"""
        user_table = db.table("users")
        UserQuery = Query()
        return user_table.get(UserQuery.email == email)




