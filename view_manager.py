class ViewManager:

    def __init__(self):
        self.frames = {}
        self.current_view = None


    def register_frame(self, name, frame):
        self.frames[name] = frame


    def hide_all(self):
        for view in self.frames.values():

            if hasattr(view, "hide"):

                view.hide()

            elif hasattr(view, "get_frame"):

                view.get_frame().pack_forget()


    def show(self, name):
        if name not in self.frames:

            raise KeyError(f"Vue inconnue : '{name}'")

        self.hide_all()
        view = self.frames[name]

        if hasattr(view, "show"):

            view.show()

        elif hasattr(view, "get_frame"):

            view.get_frame().pack(side="top", fill="both", expand=True)

        self.current_view = name

    def show_error(self, message: str, return_to: str | None = None):
        if "error" not in self.frames:
            raise KeyError("Vue 'error' non enregistrée")

        error_view = self.frames["error"]
        if hasattr(error_view, "set_message"):
            error_view.set_message(message)

        if return_to is not None and hasattr(error_view, "set_return_target"):
            error_view.set_return_target(return_to)

        self.show("error")