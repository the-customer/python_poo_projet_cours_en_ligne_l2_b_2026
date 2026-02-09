from utils.utils import Utils
class MenuStudent:
    @staticmethod
    def main_menu():
        Utils.clearScreen()
        while True:
            print("++++++++++> 🙇‍♀️ Menu Etudiant 🙇‍♂️ <++++++++++\n")
            print("1......................................... Voir mes cours")
            print("2.................................. M'inscrire à un cours")
            print("3...................................... Acheter du credit")
            print("4................................ Passer une certification")
            print("5...................................... Mes certifications")
            print("6......................................... Se déconnecter\n")
            choice = input("Choisir une option: ")
            if choice in ["1","2","3","4","5","6"]:
                return choice