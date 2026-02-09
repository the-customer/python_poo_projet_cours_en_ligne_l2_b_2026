class Utils:
    @staticmethod
    def clearScreen():
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
        
    @staticmethod
    def pause():
        input("Appuyez sur Entrée pour continuer...")