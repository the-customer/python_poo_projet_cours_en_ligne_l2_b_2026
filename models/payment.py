from tinydb import Query
from database.db import db
from models.user import User
from datetime import datetime

class Payment:
    def __init__(self, student_email: str, amount:int) -> None:
        self.student_email = student_email
        self.amount = amount
        self.date = datetime.now()
        
        
    def save_credit_payment(self) -> None:
        student = User.findByEmail(self.student_email)
        if not student:
            print("❌ L'etudiant n'existe pas!")
            return
        
        
        payment_table = db.table('payments')
        payment_table.insert({
            "email_etudiant": self.student_email,
            "amount": self.amount,
            "date":self.date.strftime("%d-%m-%Y à %I:%M")
        })
        #
        
        new_account = student["account"] + self.amount
        student_table = db.table('users')
        UserQuery = Query()
        student_table.update({'account':new_account},UserQuery.email == self.student_email)
        print(f"✅ Dépôt réussi avec succès! Nouveau solde : {new_account}")