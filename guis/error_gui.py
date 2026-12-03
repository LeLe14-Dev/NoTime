from customtkinter import CTkFrame, CTkLabel


class ErrorGui:
    def __init__(self, parent):
        self.frame = CTkFrame(parent)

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


    def get_frame(self):
        return self.frame


    def set_message(self, message: str):
        self.message_label.configure(text=message)