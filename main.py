from models.user import User
from models.student import Student
from models.course import Course

# u1 = User("Gassama Jobe","jobe@example.com","passer123","Admin")
e1 = Student("Bolo","bolo@dlfjdsk.com","12345")

# e1.save()
# print(e1.account)
# e1.addAccount(1000)
# print(e1.account)

c1 = Course("Python pour les nuls","voici le contenu du cours de python...",1500,"toto@example.com")
# c1.save()


# email = input("Entrer votre email :")
# u = User.findByEmail(email)
# if not u:
#     print("Verifier votre email")
# else:
#     passw = input("Entrer votre mot de passe :")
#     if passw != u["password"]:
#         print("Verifier votre mot de passe")
#     else:
#         print("Bienvenue",u["name"])