import customtkinter as ctk

from view_manager import ViewManager

from guis.main_gui import MainGui
from guis.error_gui import ErrorGui

class Main:
    def __init__(self):
        # Créer l'application

        ctk.set_appearance_mode("dark")

        app = ctk.CTk()

        app.title("NoTime")
        app.geometry("1200x680")
        app.resizable(False, False)

        # Initialiser le manager de vue

        vm = ViewManager()

        # Initialiser les frames

        main_gui = MainGui(app, vm)
        vm.register_frame("main_gui", main_gui)

        error_gui = ErrorGui(app, on_back=lambda: vm.show("main_gui"))
        vm.register_frame("error", error_gui)

        # Lancer l'application

        vm.show("main_gui")
        app.mainloop()


if __name__ == "__main__":
    main = Main()