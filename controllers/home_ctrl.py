from utils.utils import Utils
class HomeController:
    @staticmethod
    def home():
        from views.menu import Menu as VM
        from controllers.user_ctrl import UserController as UC
        while True:
            choice = VM.main_menu()
            if choice == "1":
                UC.register()
                Utils.pause()
            elif choice == "2":
                user = UC.login()
                print(f"Bienvenue {user['name']}!") #type: ignore
                Utils.pause()
                if user['role'] == "ETUDIANT": #type: ignore
                    from views.menu_student import MenuStudent as VMS
                    while True:
                        choice = VMS.main_menu()
                        # ....
                        if choice == "6":
                            break
                Utils.pause()
            else:
                print("Merci d'avoir utilisé notre plateforme, à bientôt!")
                break