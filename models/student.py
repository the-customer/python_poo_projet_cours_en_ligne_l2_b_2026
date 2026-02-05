from models.user import User
class Student(User):
    def __init__(self, name, email, password):
        super().__init__(name, email, password, role="Etudiant")
        self.account = 0
    def addAccount(self,amount):
        self.account += amount

