from models.user import User
from models.student import Student
from models.prof import Prof
from models.admin import Admin

class UserController:
    @staticmethod
    def register():
        name = input("Nom ? ")
        email = input("Email ? ")
        password = input("Mot de passe ? ")
        while True:
            role = input("Role ? [ETUDIANT, PROFESSEUR, ADMIN] ").upper()
            if role in ["ETUDIANT", "PROFESSEUR", "ADMIN"]:
                break
        if role == "ETUDIANT":
            user = Student(name,email,password)
        elif role == "PROFESSEUR":
            user = Prof(name,email,password)
        else:
            user = Admin(name,email,password)
        user.save()
        print(f"<{user.role}> {user.name} a été créé avec succès")

    @staticmethod
    def login():
        print("----------------CONNEXION : \n")
        email = input("Email           ? ")
        password = input("Mot de passe ? ")
        
        user = User.findByEmail(email)
        
        if user and user['password'] == password: # type: ignore
            return user
        else:
            print("Email ou mot de passe invalide!")
            return None
    
