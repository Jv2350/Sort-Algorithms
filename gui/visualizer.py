import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from utils.colors import COLORS


class Visualizer(ctk.CTkFrame):
    """Matplotlib-embedded visualizer frame."""

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.fig, self.ax = plt.subplots(figsize=(8, 4))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        self.fig.tight_layout()
        self._last_arr = []

        # responsive
        self.bind("<Configure>", self._on_resize)

    def _resolve_color(self, key):
        if not key:
            return COLORS["default"]
        return COLORS.get(key, key)

    def draw_array(self, arr, color_map=None):
        self._last_arr = arr or []
        self.ax.clear()
        if not arr:
            self.ax.text(0.5, 0.5, "No data", ha="center", va="center", color=COLORS["text"], transform=self.ax.transAxes)
            self.canvas.draw_idle()
            return
        color_map = color_map or {}
        colors = [self._resolve_color(color_map.get(i)) for i in range(len(arr))]
        self.ax.bar(range(len(arr)), arr, color=colors, align="center")
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        self.fig.tight_layout()
        self.canvas.draw_idle()

    def _on_resize(self, event):
        w = event.width / self.fig.dpi
        h = event.height / self.fig.dpi
        if w > 0 and h > 0:
            self.fig.set_size_inches(w, h)
            self.canvas.draw_idle()