from tkinter import *
from tkinter import ttk
from tkinter.messagebox import showinfo


class Window:
    def __init__(self):
        self.root = Tk()
        self.root.title("🗓️Advent Calendar & RoadMap")
        self.root.geometry("1280x720")
        self.root.minsize(1280, 720)
        self.root.maxsize(1280, 720)

        self.calendar()

        self.root.mainloop()


    def calendar(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=BOTH, expand=True)

        tab1 = ttk.Frame(notebook)
        notebook.add(tab1, text="🗓️Адвент-календарь & Трекер")

        btn1 = ttk.Button(tab1, text="Кнопка на первой вкладке")
        btn1.pack(pady=20)


if __name__ == "__main__":
    Window()
