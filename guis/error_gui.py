from customtkinter import CTkFrame, CTkLabel, CTkButton


class ErrorGui:
    def __init__(self, parent, on_back=None):
        self.frame = CTkFrame(parent)
        self.on_back = on_back

        CTkLabel(
            self.frame,
            text="Erreur",
            font=("Segoe UI", 32, "bold"),
            text_color="#ff5555",
        ).pack(pady=(160, 20))

        # Le label qui recevra la string d'erreur
        self.message_label = CTkLabel(
            self.frame,
            text="",
            font=("Segoe UI", 20),
            text_color="white",
            wraplength=800,  # revient à la ligne automatiquement si le message est long
        )
        self.message_label.pack(pady=(0, 40))

        if self.on_back:
            CTkButton(
                self.frame,
                text="Retour",
                font=("Segoe UI", 18),
                command=self.on_back,
            ).pack()

    def set_message(self, message: str):
        self.message_label.configure(text=message)

    def show(self):
        self.frame.pack(side="top", fill="both", expand=True)

    def hide(self):
        self.frame.pack_forget()