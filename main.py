import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

BG = "#1e242b"
CARD = "#262e37"
TEXT = "#e6e6e6"
ACCENT = "#4c9aff"


class Window:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🗓️Advent Calendar & RoadMap")
        self.root.geometry("1280x720")
        self.root.minsize(1280, 720)
        self.root.maxsize(1280, 720)
        self.root.configure(bg=BG)

        self.draw()

        self.root.mainloop()

    def setup_styles(self):
        style = ttk.Style()
        # "clam" allows styling backgrounds/colors, unlike the default Windows "vista" theme
        style.theme_use("clam")

        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=TEXT)
        style.configure(
            "TButton",
            font=("Arial", 12),
            padding=(12, 8),
            background=CARD,
            foreground=TEXT,
            borderwidth=0,
        )
        style.map(
            "TButton",
            background=[("active", ACCENT)],
            foreground=[("active", BG)],
        )

        style.configure("Card.TFrame", background=CARD)

        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            font=("Arial", 14, "bold"),
            padding=[20, 10],
            background=CARD,
            foreground=TEXT,
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", ACCENT)],
            foreground=[("selected", BG)],
        )

    def calendar(self, parent):
        # Здесь будет код для интерфейса вкладки "Адвент-календарь & Трекер"
        label = ttk.Label(parent, text="Это вкладка Адвент-календарь & Трекер", font=("Arial", 16))
        label.pack(pady=20, anchor="w")
        btn = ttk.Button(parent, text="Кнопка на первой вкладке")
        btn.pack(pady=20, anchor="w")

    def roadmap(self, parent):
        # Здесь будет код для интерфейса вкладки "RoadMaps / Карты развития"
        label = ttk.Label(parent, text="📋Мои RoadMaps (Планы)", font=("Arial", 16))
        label.pack(fill=tk.X, pady=(0, 20), anchor="w")

        left_card = ttk.Frame(parent, style="Card.TFrame", width=360)
        left_card.pack(side=tk.LEFT, fill=tk.Y, padx=(20, 10), pady=20)
        left_card.pack_propagate(False)

        btn_create = ttk.Button(left_card, text="➕ Создать новый RoadMap")
        btn_create.pack(fill=tk.X, pady=(0, 20), anchor="w")

    def draw(self):
        self.setup_styles()

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        tab1 = ttk.Frame(self.notebook)
        tab2 = ttk.Frame(self.notebook)

        self.notebook.add(tab1, text="🗓️Адвент-календарь & Трекер")
        self.notebook.add(tab2, text="🗺️RoadMaps / Карты развития")

        self.calendar(tab1)
        self.roadmap(tab2)


if __name__ == "__main__":
    Window()
