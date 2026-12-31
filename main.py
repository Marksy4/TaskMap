import json
import tkinter as tk
from pathlib import Path
from tkinter import ttk
from tkinter.messagebox import showinfo

BG = "#1f2833"
PANEL = "#28323d"
FIELD = "#1f2833"
BORDER = "#405063"
ACCENT = "#2f86a3"
ACCENT_HOVER = "#3a9fc0"
GREEN = "#23a56b"
TEXT = "#e6edf3"
MUTED = "#9aabba"

FONT = "Segoe UI"

DATA_FILE = Path(__file__).with_name("roadmap_data.json")

# Placeholder data for the layout preview only
DEMO_PLANS = [
    "⭐  Изучить Python & GUI  ›",
    "⚙  Разработка пет-проекта",
    "🏃  Спортивная подготовка 2027",
    "📚  Книжный вызов (12 книг)",
    "🌐  Изучение веб-разработки",
]

DEMO_STEPS = [
    ("Шаг 1: Основы синтаксиса и ООП — Выполнено", True),
    ("Шаг 2: Модули, функции и работа с JSON — Выполнено", True),
    ("Шаг 3: Разработка GUI на Tkinter и ttk — Выполнено", True),
    ("Шаг 4: Интеграция базы данных SQLite — В процессе", False),
    ("Шаг 5: Сборка в исполняемый файл (.exe)", False),
    ("Шаг 6: Финальный пет-проект и публикация на GitHub", False),
]

DEMO_PLAN_TITLE = "Изучить Python & GUI"
DEMO_STATUS = "Вкладка: RoadMaps • Выбран план: Изучить Python & GUI • Tkinter Python App • Сохранено в roadmap_data.json"


def load_data():
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            showinfo("Ошибка", "Не удалось загрузить данные из roadmap_data.json. Используются данные по умолчанию.")
    return []


def save_data(roadmaps):
    # TODO: записать список планов в DATA_FILE
    pass


class Window:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🗓️ Advent Calendar & RoadMaps • Python Tkinter UI")
        self.root.geometry("1280x720")
        self.root.minsize(1100, 650)
        self.root.configure(bg=BG)

        self.draw()
        self.roadmaps = load_data()

        self.root.mainloop()

    # ------------------------------------------------------------------ styles
    def setup_styles(self):
        style = ttk.Style()
        # "clam" allows styling backgrounds/colors, unlike the default Windows "vista" theme
        style.theme_use("clam")

        style.configure("TFrame", background=BG)

        style.configure(
            "TNotebook",
            background=BG,
            borderwidth=0,
            tabmargins=[16, 10, 16, 0],
        )
        style.configure(
            "TNotebook.Tab",
            font=(FONT, 12, "bold"),
            padding=[22, 10],
            background="#2b3541",
            foreground=MUTED,
            borderwidth=0,
            focuscolor="#2b3541",
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", ACCENT), ("active", "#34424f")],
            foreground=[("selected", "#ffffff"), ("active", TEXT)],
            padding=[("selected", [22, 10])],
        )

        self._configure_button_style(
            style,
            "Primary.TButton",
            background="#27333f",
            border=ACCENT,
            foreground=TEXT,
            active_bg="#32424f",
            active_border=ACCENT_HOVER,
        )
        self._configure_button_style(
            style,
            "Card.TButton",
            background="#2b3642",
            border=BORDER,
            foreground=TEXT,
            active_bg="#364351",
            active_border="#55697e",
        )
        self._configure_button_style(
            style,
            "Muted.TButton",
            background="#2b3642",
            border=BORDER,
            foreground=MUTED,
            active_bg="#364351",
            active_border="#55697e",
        )
        self._configure_button_style(
            style,
            "Add.TButton",
            background="#27333f",
            border=BORDER,
            foreground=TEXT,
            active_bg="#2f5c6b",
            active_border=ACCENT,
        )

        style.configure(
            "Card.TLabelframe",
            background=PANEL,
            bordercolor=BORDER,
            lightcolor=PANEL,
            darkcolor=PANEL,
            relief="solid",
            borderwidth=1,
        )
        style.configure(
            "Card.TLabelframe.Label",
            background=PANEL,
            foreground=TEXT,
            font=(FONT, 12, "bold"),
        )

        style.configure("Card.TFrame", background=PANEL)
        style.configure("Card.TLabel", background=PANEL, foreground=TEXT, font=(FONT, 11))
        style.configure("Muted.TLabel", background=PANEL, foreground=MUTED, font=(FONT, 10))

        style.configure(
            "Card.TCheckbutton",
            background=PANEL,
            foreground=TEXT,
            font=(FONT, 12),
            focuscolor=PANEL,
            padding=(0, 5),
            indicatorbackground=FIELD,
            indicatorforeground=TEXT,
            indicatorcolor=FIELD,
            indicatorsize=14,
        )
        style.map(
            "Card.TCheckbutton",
            background=[("active", PANEL)],
            foreground=[("active", "#ffffff")],
            indicatorbackground=[("selected", FIELD), ("active", "#2a3846")],
            indicatorforeground=[("selected", "#ffffff")],
        )

        style.configure(
            "Green.Horizontal.TProgressbar",
            troughcolor=FIELD,
            background=GREEN,
            bordercolor=BORDER,
            lightcolor=GREEN,
            darkcolor=GREEN,
            thickness=20,
        )

        style.configure(
            "Dark.TEntry",
            fieldbackground=FIELD,
            foreground=TEXT,
            bordercolor=BORDER,
            lightcolor=FIELD,
            darkcolor=FIELD,
            insertcolor=TEXT,
            padding=(8, 7),
            font=(FONT, 11),
        )
        style.map("Dark.TEntry", bordercolor=[("focus", ACCENT)])

        style.configure("Status.TFrame", background=BG)
        style.configure("Status.TLabel", background=BG, foreground=MUTED, font=(FONT, 10))

    @staticmethod
    def _configure_button_style(style, name, background, border, foreground,
                                active_bg, active_border):
        style.configure(
            name,
            font=(FONT, 11),
            padding=(14, 9),
            background=background,
            foreground=foreground,
            bordercolor=border,
            lightcolor=background,
            darkcolor=background,
            relief="solid",
            borderwidth=1,
            focuscolor=background,
        )
        style.map(
            name,
            background=[("active", active_bg)],
            foreground=[("active", "#ffffff")],
            bordercolor=[("active", active_border)],
        )

    # ------------------------------------------------------------- root layout
    def draw(self):
        self.setup_styles()

        self.create_status_bar()

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        tab1 = ttk.Frame(self.notebook)
        tab2 = ttk.Frame(self.notebook)

        self.notebook.add(tab1, text="🗓️ Адвент-календарь & Трекер")
        self.notebook.add(tab2, text="🗺️ RoadMaps / Карты развития")

        self.calendar(tab1)
        self.roadmap(tab2)

    def create_status_bar(self):
        bar = ttk.Frame(self.root, style="Status.TFrame", padding=(16, 8))
        bar.pack(side=tk.BOTTOM, fill=tk.X)

        self.status_label = ttk.Label(bar, text=DEMO_STATUS, style="Status.TLabel")
        self.status_label.pack(side=tk.LEFT)

    # ------------------------------------------------------------ calendar tab
    def calendar(self, parent):
        # Заглушка: макет этой вкладки ещё не готов
        container = ttk.Frame(parent, padding=(24, 20))
        container.pack(fill=tk.BOTH, expand=True)

        label = ttk.Label(
            container,
            text="🗓️ Адвент-календарь & Трекер",
            font=(FONT, 16, "bold"),
        )
        label.pack(pady=(0, 12), anchor="w")

        hint = ttk.Label(
            container,
            text="Здесь появится сетка дней и трекер привычек.",
            foreground=MUTED,
            font=(FONT, 11),
        )
        hint.pack(anchor="w")

    # ------------------------------------------------------------- roadmap tab
    def roadmap(self, parent):
        container = ttk.Frame(parent, padding=(16, 12, 16, 8))
        container.pack(fill=tk.BOTH, expand=True)

        left_panel = self.create_plans_panel(container)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 12))

        right_panel = self.create_details_panel(container)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def create_plans_panel(self, parent):
        panel = ttk.LabelFrame(
            parent,
            text="📋 Мои RoadMaps (Планы)",
            style="Card.TLabelframe",
            padding=16,
            width=360,
            height=600,
        )
        panel.pack_propagate(False)

        btn_create = ttk.Button(
            panel,
            text="➕ Создать новый RoadMap",
            style="Primary.TButton",
        )
        btn_create.pack(fill=tk.X, pady=(0, 14))

        list_frame = ttk.Frame(panel, style="Card.TFrame")
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 14))

        self.plans_listbox = tk.Listbox(
            list_frame,
            bg="#212a34",
            fg=TEXT,
            selectbackground="#3d4b5a",
            selectforeground="#ffffff",
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor=BORDER,
            relief=tk.FLAT,
            bd=0,
            activestyle="none",
            exportselection=False,
            font=(FONT, 12),
        )
        self.plans_listbox.pack(fill=tk.BOTH, expand=True)

        for plan in DEMO_PLANS:
            self.plans_listbox.insert(tk.END, f"  {plan}")
        self.plans_listbox.selection_set(0)

        btn_delete = ttk.Button(
            panel,
            text="🗑 Удалить выбранный",
            style="Muted.TButton",
        )
        btn_delete.pack(fill=tk.X)

        return panel

    def create_details_panel(self, parent):
        panel = ttk.LabelFrame(
            parent,
            text=f"Выбранный RoadMap: {DEMO_PLAN_TITLE}",
            style="Card.TLabelframe",
            padding=(18, 14),
        )

        self.create_progress_section(panel)
        self.create_steps_section(panel)
        self.create_add_step_row(panel)

        return panel

    def create_progress_section(self, parent):
        self.progress_label = ttk.Label(
            parent,
            text="Прогресс: 50% (выполнено 3 из 6 шагов)",
            style="Card.TLabel",
        )
        self.progress_label.pack(anchor="w", pady=(0, 10))

        self.progress_bar = ttk.Progressbar(
            parent,
            style="Green.Horizontal.TProgressbar",
            mode="determinate",
            maximum=100,
            value=50,
        )
        self.progress_bar.pack(fill=tk.X, pady=(0, 18))

    def create_steps_section(self, parent):
        steps_frame = ttk.Frame(parent, style="Card.TFrame")
        steps_frame.pack(fill=tk.BOTH, expand=True)

        self.step_vars = []
        for text, checked in DEMO_STEPS:
            var = tk.BooleanVar(value=checked)
            self.step_vars.append(var)
            cb = ttk.Checkbutton(
                steps_frame,
                text=text,
                variable=var,
                style="Card.TCheckbutton",
            )
            cb.pack(anchor="w", pady=2)

    def create_add_step_row(self, parent):
        row = ttk.Frame(parent, style="Card.TFrame")
        row.pack(fill=tk.X, pady=(14, 0))

        label = ttk.Label(row, text="Добавить новый шаг:", style="Card.TLabel")
        label.pack(side=tk.LEFT, padx=(0, 10))

        self.step_entry = ttk.Entry(row, style="Dark.TEntry")
        self.step_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self._set_placeholder(self.step_entry, "Введите название шага...")

        btn_add = ttk.Button(row, text="➕ Добавить шаг", style="Add.TButton")
        btn_add.pack(side=tk.LEFT)

    @staticmethod
    def _set_placeholder(entry, text):
        entry.insert(0, text)
        entry.configure(foreground=MUTED)

        def on_focus_in(_event):
            if entry.get() == text:
                entry.delete(0, tk.END)
                entry.configure(foreground=TEXT)

        def on_focus_out(_event):
            if not entry.get():
                entry.insert(0, text)
                entry.configure(foreground=MUTED)

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)


if __name__ == "__main__":
    Window()
