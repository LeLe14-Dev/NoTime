from customtkinter import *

import view_manager

class MainGui:
    def __init__(self, app, vm: view_manager.ViewManager):
        self.app = app
        self.vm = vm

        # Création de la frame

        self.frame = CTkFrame(app)
        self.frame.pack(side="top", fill="both", expand=True)

        # Création des widgets

        CTkLabel(self.frame,
                 text="⏳ NoTime ⏳",
                 font=("Segoe UI", 40),
                 text_color="white"
                 ).pack(pady=(200, 0))


        CTkButton(self.frame,
                  text="Chrono",
                  font=("Segoe UI", 30),
                  fg_color="gray",
                  hover_color="black",
                  corner_radius=20,
                  command=self.chrono_click
                  ).place(relx=0.40, rely=0.5, anchor="center") # pack(pady=(50, 0), padx=(100, 0))


        CTkButton(self.frame,
                  text="Timer",
                  font=("Segoe UI", 30),
                  fg_color="gray",
                  hover_color="black",
                  corner_radius=20,
                  command=self.timer_click
                  ).place(relx=0.60, rely=0.5, anchor="center")


        CTkLabel(self.frame,
                 text="Version : Release 1.0",
                 font=("Segoe UI", 15),
                 text_color="white"
                 ).place(relx=0.90, rely=0.95, anchor="center")


    def get_frame(self):
        return self.frame


    def chrono_click(self):
        self.vm.hide_all()

        self.vm.show_error("Le menu 'Chronomètre' n'existe pas !")


    def timer_click(self):
        self.vm.hide_all()

        self.vm.show_error("Le menu 'Minuteur' n'existe pas !")
