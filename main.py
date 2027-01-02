import calendar
import json
import tkinter as tk
from datetime import date
from pathlib import Path
from tkinter import ttk
from tkinter.messagebox import showinfo

BG = "#1b2430"
PANEL = "#24303c"
FIELD = "#1b2430"
CARD = "#2c3a48"
BORDER = "#3c4d5f"
ACCENT = "#2f86a3"
ACCENT_HOVER = "#3a9fc0"
GREEN = "#23a56b"
TEXT = "#e8eef4"
MUTED = "#93a4b5"

FONT = "Segoe UI"

MONTHS = [
    "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
    "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь",
]
WEEKDAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

DATA_FILE = Path(__file__).with_name("roadmap_data.json")


def load_data():
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            showinfo("Ошибка", "Не удалось загрузить данные из roadmap_data.json. Используются данные по умолчанию.")
    return []


def save_data(roadmaps):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(roadmaps, f, ensure_ascii=False, indent=4)
    except IOError:
        showinfo("Ошибка", "Не удалось сохранить данные в roadmap_data.json.")


class Window:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🗓️ Advent Calendar & RoadMaps")
        self.root.geometry("1280x760")
        self.root.minsize(1100, 680)
        self.root.configure(bg=BG)

        self.roadmaps = load_data()
        self.draw()

        self.root.mainloop()

    # ------------------------------------------------------------------ styles
    def setup_styles(self):
        style = ttk.Style()
        # "clam" allows styling backgrounds/colors, unlike the default Windows "vista" theme
        style.theme_use("clam")

        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=TEXT, font=(FONT, 11))
        style.configure("Heading.TLabel", font=(FONT, 18, "bold"))
        style.configure("Subtle.TLabel", background=BG, foreground=MUTED, font=(FONT, 10))

        style.configure("TNotebook", background=BG, borderwidth=0, tabmargins=[16, 10, 16, 0])
        style.configure(
            "TNotebook.Tab",
            font=(FONT, 12, "bold"),
            padding=[24, 11],
            background="#273340",
            foreground=MUTED,
            borderwidth=0,
            focuscolor="#273340",
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", ACCENT), ("active", "#324150")],
            foreground=[("selected", "#ffffff"), ("active", TEXT)],
        )

        self._button_style(style, "Primary.TButton", "#27333f", ACCENT, TEXT, "#32424f", ACCENT_HOVER, (14, 9))
        self._button_style(style, "Muted.TButton", "#2b3642", BORDER, MUTED, "#364351", "#55697e", (14, 9))
        self._button_style(style, "Day.TButton", "#2b3642", BORDER, TEXT, "#364351", ACCENT, (6, 12))
        self._button_style(style, "Today.TButton", ACCENT, ACCENT_HOVER, "#ffffff", ACCENT_HOVER, ACCENT_HOVER, (6, 12))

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
        style.configure("Weekday.TLabel", background=PANEL, foreground=MUTED, font=(FONT, 9, "bold"))
        style.configure("Streak.TLabel", background=PANEL, foreground=TEXT, font=(FONT, 36, "bold"))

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
        )

        style.configure(
            "Green.Horizontal.TProgressbar",
            troughcolor=FIELD,
            background=GREEN,
            bordercolor=BORDER,
            lightcolor=GREEN,
            darkcolor=GREEN,
            thickness=18,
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
    def _button_style(style, name, background, border, foreground,
                      active_bg, active_border, padding):
        style.configure(
            name,
            font=(FONT, 11),
            padding=padding,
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

    # ------------------------------------------------------------------ layout
    def draw(self):
        self.setup_styles()
        self.create_status_bar()

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        tab1 = ttk.Frame(self.notebook)
        tab2 = ttk.Frame(self.notebook)

        self.notebook.add(tab1, text="🗓️ Адвент-календарь & Трекер")
        self.notebook.add(tab2, text="🗺️ RoadMaps / Карты развития")

        self.build_calendar(tab1)
        self.build_roadmap(tab2)

    def create_status_bar(self):
        bar = ttk.Frame(self.root, style="Status.TFrame", padding=(16, 8))
        bar.pack(side=tk.BOTTOM, fill=tk.X)

        self.status_label = ttk.Label(
            bar,
            text="Advent Calendar & RoadMap • данные хранятся в roadmap_data.json",
            style="Status.TLabel",
        )
        self.status_label.pack(side=tk.LEFT)

    # ------------------------------------------------------------ calendar tab
    def build_calendar(self, parent):
        today = date.today()

        container = ttk.Frame(parent, padding=(16, 12, 16, 10))
        container.pack(fill=tk.BOTH, expand=True)

        header = ttk.Frame(container)
        header.pack(fill=tk.X, pady=(0, 12))
        ttk.Label(header, text="🗓️ Адвент-календарь", style="Heading.TLabel").pack(side=tk.LEFT)
        ttk.Label(
            header,
            text=f"{MONTHS[today.month - 1]} {today.year}",
            style="Subtle.TLabel",
        ).pack(side=tk.LEFT, padx=(12, 0), pady=(7, 0))

        content = ttk.Frame(container)
        content.pack(fill=tk.BOTH, expand=True)

        calendar_panel = ttk.LabelFrame(
            content,
            text="Дни месяца",
            style="Card.TLabelframe",
            padding=(14, 12),
        )
        calendar_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 12))

        self.build_calendar_grid(calendar_panel, today)

        side = ttk.Frame(content, width=340)
        side.pack(side=tk.LEFT, fill=tk.Y)
        side.pack_propagate(False)
        self.build_calendar_side(side, today)

    def build_calendar_grid(self, parent, today):
        for col, name in enumerate(WEEKDAYS):
            parent.columnconfigure(col, weight=1, uniform="day")
            ttk.Label(parent, text=name, style="Weekday.TLabel").grid(
                row=0, column=col, sticky="nsew", pady=(0, 8)
            )

        weeks = calendar.monthcalendar(today.year, today.month)
        for row, week in enumerate(weeks, start=1):
            parent.rowconfigure(row, weight=1)
            for col, day in enumerate(week):
                if day == 0:
                    continue
                style = "Today.TButton" if day == today.day else "Day.TButton"
                ttk.Button(parent, text=str(day), style=style).grid(
                    row=row, column=col, sticky="nsew", padx=4, pady=4
                )

    def build_calendar_side(self, parent, today):
        streak_card = ttk.LabelFrame(
            parent,
            text="🔥 Серия",
            style="Card.TLabelframe",
            padding=(16, 12),
        )
        streak_card.pack(fill=tk.X, pady=(0, 12))

        streak_row = ttk.Frame(streak_card, style="Card.TFrame")
        streak_row.pack(fill=tk.X)
        ttk.Label(streak_row, text="0", style="Streak.TLabel").pack(side=tk.LEFT)
        ttk.Label(streak_row, text="дней подряд", style="Card.TLabel").pack(
            side=tk.LEFT, padx=(12, 0), pady=(16, 0)
        )
        ttk.Label(
            streak_card,
            text="Лучшая серия: 0 дней  •  Всего отмечено: 0",
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(6, 0))

        note_card = ttk.LabelFrame(
            parent,
            text="📝 Запись дня",
            style="Card.TLabelframe",
            padding=(16, 12),
        )
        note_card.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            note_card,
            text=f"Сегодня, {today.strftime('%d.%m.%Y')}",
            style="Card.TLabel",
        ).pack(anchor="w", pady=(0, 8))

        self.day_note = tk.Text(
            note_card,
            height=8,
            bg=FIELD,
            fg=TEXT,
            insertbackground=TEXT,
            relief=tk.FLAT,
            bd=0,
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor=ACCENT,
            font=(FONT, 11),
            wrap=tk.WORD,
            padx=10,
            pady=8,
        )
        self.day_note.pack(fill=tk.BOTH, expand=True)

        ttk.Button(note_card, text="💾 Сохранить запись", style="Primary.TButton").pack(
            fill=tk.X, pady=(12, 0)
        )

    # ------------------------------------------------------------- roadmap tab
    def build_roadmap(self, parent):
        container = ttk.Frame(parent, padding=(16, 12, 16, 10))
        container.pack(fill=tk.BOTH, expand=True)

        left_panel = self.create_plans_panel(container)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 12))

        right_panel = self.create_details_panel(container)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def create_plans_panel(self, parent):
        panel = ttk.LabelFrame(
            parent,
            text="📋 Мои RoadMaps",
            style="Card.TLabelframe",
            padding=16,
            width=340,
        )
        panel.pack_propagate(False)

        ttk.Button(panel, text="➕ Создать новый RoadMap", style="Primary.TButton").pack(
            fill=tk.X, pady=(0, 14)
        )

        list_frame = ttk.Frame(panel, style="Card.TFrame")
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 14))

        self.plans_listbox = tk.Listbox(
            list_frame,
            bg=FIELD,
            fg=TEXT,
            selectbackground=ACCENT,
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

        self.plans_empty = ttk.Label(
            list_frame,
            text="Планов пока нет\nСоздайте первый RoadMap",
            style="Muted.TLabel",
            justify=tk.CENTER,
        )
        self.refresh_plan_list()

        ttk.Button(panel, text="🗑 Удалить выбранный", style="Muted.TButton").pack(fill=tk.X)

        return panel

    def create_details_panel(self, parent):
        panel = ttk.LabelFrame(
            parent,
            text="Выбранный RoadMap",
            style="Card.TLabelframe",
            padding=(20, 16),
        )

        top_row = ttk.Frame(panel, style="Card.TFrame")
        top_row.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(top_row, text="Прогресс: 0%", style="Card.TLabel").pack(side=tk.LEFT)
        ttk.Label(top_row, text="выполнено 0 из 0 шагов", style="Muted.TLabel").pack(
            side=tk.RIGHT
        )

        self.progress_bar = ttk.Progressbar(
            panel,
            style="Green.Horizontal.TProgressbar",
            mode="determinate",
            maximum=100,
            value=0,
        )
        self.progress_bar.pack(fill=tk.X, pady=(0, 18))

        self.steps_frame = ttk.Frame(panel, style="Card.TFrame")
        self.steps_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            self.steps_frame,
            text="Шагов пока нет.\nДобавьте первый шаг в поле ниже.",
            style="Muted.TLabel",
            justify=tk.CENTER,
        ).pack(expand=True)

        row = ttk.Frame(panel, style="Card.TFrame")
        row.pack(fill=tk.X, pady=(14, 0))

        ttk.Label(row, text="Новый шаг:", style="Card.TLabel").pack(
            side=tk.LEFT, padx=(0, 10)
        )

        self.step_entry = ttk.Entry(row, style="Dark.TEntry")
        self.step_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self._set_placeholder(self.step_entry, "Введите название шага...")

        ttk.Button(
            row,
            text="➕ Добавить шаг",
            style="Primary.TButton",
            command=lambda: save_data(self.roadmaps),
        ).pack(side=tk.LEFT)

        return panel

    def refresh_plan_list(self):
        self.plans_listbox.delete(0, tk.END)
        for roadmap in self.roadmaps:
            title = roadmap.get("title", "Без названия") if isinstance(roadmap, dict) else str(roadmap)
            self.plans_listbox.insert(tk.END, f"  {title}")

        if self.roadmaps:
            self.plans_empty.place_forget()
        else:
            self.plans_empty.place(relx=0.5, rely=0.5, anchor="center")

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
