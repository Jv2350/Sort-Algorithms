import customtkinter as ctk
from .controls import ControlsFrame
from .visualizer import Visualizer
from utils.array_generator import generate_array
from utils.helpers import parse_range, run_sort


class SortingApp(ctk.CTk):
    """Main application window (OOP)."""

    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("dark-blue")

        self.title("Sorting Visualizer")
        self.geometry("1000x650")
        self.minsize(700, 500)

        # application state
        self.arr = []
        self.sorting_handle = None
        self.delay = 200  # milliseconds per step (adjustable)

        # layout
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.controls = ControlsFrame(
            self,
            on_generate=self.generate_array,
            on_start=self.start_sort,
            on_reset=self.reset,
            on_exit=self.exit_app,
        )
        self.controls.grid(row=0, column=0, sticky="ew", padx=12, pady=8)

        self.visualizer = Visualizer(self)
        self.visualizer.grid(row=1, column=0, sticky="nsew", padx=12, pady=8)

        self.status_var = ctk.StringVar(value="Ready")
        self.status_label = ctk.CTkLabel(self, textvariable=self.status_var, anchor="w")
        self.status_label.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 8))

    def generate_array(self, size, range_str):
        min_v, max_v = parse_range(range_str)
        try:
            size = int(size)
        except Exception:
            size = 20
        size = max(0, min(200, size))  # guard: reasonable limits
        self.arr = generate_array(size, min_v, max_v)
        self.visualizer.draw_array(self.arr)
        self.status_var.set(f"Generated array ({len(self.arr)} items)")

    def start_sort(self, algorithm_name):
        if not self.arr:
            self.status_var.set("No array to sort. Generate first.")
            return
        if self.sorting_handle:
            self.status_var.set("Already sorting.")
            return

        if algorithm_name == "Bubble Sort":
            from algorithms.bubble_sort import bubble_sort

            gen = bubble_sort(self.arr.copy())
        else:
            from algorithms.linear_sort import linear_sort

            gen = linear_sort(self.arr.copy())

        self.status_var.set(f"Sorting ({algorithm_name})...")
        self.controls.set_buttons_state(active=False)

        # run_sort returns a handle with a cancel() we keep in self.sorting_handle
        self.sorting_handle = run_sort(self, gen, self.visualizer, self.delay, self._on_sort_complete)

    def _on_sort_complete(self):
        self.status_var.set("Completed")
        self.controls.set_buttons_state(active=True)
        self.sorting_handle = None

    def reset(self):
        if self.sorting_handle:
            try:
                self.sorting_handle["cancel"]()
            except Exception:
                pass
            self.sorting_handle = None
        self.arr = []
        self.visualizer.draw_array([])
        self.status_var.set("Reset")
        self.controls.set_buttons_state(active=True)

    def exit_app(self):
        if self.sorting_handle:
            try:
                self.sorting_handle["cancel"]()
            except Exception:
                pass
        self.destroy()