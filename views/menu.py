from utils.utils import Utils
class Menu:
    @staticmethod
    def main_menu():
        while True:
            Utils.clearScreen()
            print("++++++++++> Plateform de Cours en ligne <++++++++++\n")
            print("1......................................... S'inscrire")
            print("2....................................... Se connecter")
            print("3............................................ Quitter")
            choice = input("Votre choix ? ")
            if choice in ["1","2","3"]:
                return choice