from tinydb import Query
from models.user import User
from database.db import db
class Student(User):
    def __init__(self, name, email, password):
        super().__init__(name, email, password, role="ETUDIANT")
        self._account  = 0

    @property
    def account(self) -> int:
        return self._account

    # @account.setter
    # def account(self, account: int) ->None:
    #     self._account = account

    def addAccount(self,amount:int) ->None:
        self._account += amount
        
    def save(self):
        super().save()
        #
        user_table = db.table('users')
        UserQuery = Query()
        user_table.update({'account': 0},UserQuery.email == self.email)
        
    

