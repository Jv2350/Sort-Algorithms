import customtkinter as ctk


class ControlsFrame(ctk.CTkFrame):
    """Top controls: entries, optionmenu, and buttons."""

    def __init__(self, master, on_generate, on_start, on_reset, on_exit, **kwargs):
        super().__init__(master, **kwargs)
        self.on_generate = on_generate
        self.on_start = on_start
        self.on_reset = on_reset
        self.on_exit = on_exit

        self.size_var = ctk.StringVar(value="20")
        self.range_var = ctk.StringVar(value="1-100")
        self.alg_var = ctk.StringVar(value="Linear Sort")

        # grid layout
        self.columnconfigure((0, 1, 2, 3, 4, 5), weight=1)

        ctk.CTkLabel(self, text="Array Size:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.size_entry = ctk.CTkEntry(self, width=100, textvariable=self.size_var)
        self.size_entry.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        ctk.CTkLabel(self, text="Value Range:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.range_entry = ctk.CTkEntry(self, width=140, textvariable=self.range_var)
        self.range_entry.grid(row=0, column=3, padx=5, pady=5, sticky="w")

        ctk.CTkLabel(self, text="Algorithm:").grid(row=0, column=4, padx=5, pady=5, sticky="w")
        self.alg_menu = ctk.CTkOptionMenu(self, values=["Linear Sort", "Bubble Sort"], variable=self.alg_var)
        self.alg_menu.grid(row=0, column=5, padx=5, pady=5, sticky="w")

        # buttons
        self.generate_btn = ctk.CTkButton(self, text="Generate Array", corner_radius=8, command=self._generate)
        self.generate_btn.grid(row=1, column=0, padx=8, pady=8)

        self.start_btn = ctk.CTkButton(self, text="Start Sorting", corner_radius=8, command=self._start)
        self.start_btn.grid(row=1, column=1, padx=8, pady=8)

        self.reset_btn = ctk.CTkButton(self, text="Reset", corner_radius=8, command=self._reset)
        self.reset_btn.grid(row=1, column=2, padx=8, pady=8)

        self.exit_btn = ctk.CTkButton(self, text="Exit", corner_radius=8, command=self._exit)
        self.exit_btn.grid(row=1, column=3, padx=8, pady=8)

    def _generate(self):
        try:
            size = int(self.size_var.get())
        except Exception:
            size = 20
        range_str = self.range_var.get()
        self.on_generate(size, range_str)

    def _start(self):
        alg = self.alg_var.get()
        self.on_start(alg)

    def _reset(self):
        self.on_reset()

    def _exit(self):
        self.on_exit()

    def set_buttons_state(self, active=True):
        state = "normal" if active else "disabled"
        self.generate_btn.configure(state=state)
        self.start_btn.configure(state=state)
        self.reset_btn.configure(state=state)