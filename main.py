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

        self.drow()

        self.root.mainloop()


    def calendar(self, parent):
        # Здесь будет код для интерфейса вкладки "Адвент-календарь & Трекер"
        label = ttk.Label(parent, text="Это вкладка Адвент-календарь & Трекер", font=("Arial", 16))
        label.pack(pady=20, anchor="w")
        btn = ttk.Button(parent, text="Кнопка на первой вкладке")
        btn.pack(pady=20, anchor="w")


    def roadmap(self, parent):
        # Здесь будет код для интерфейса вкладки "RoadMaps / Карты развития"
        label = ttk.Label(parent, text="📋Мои RoadMaps (Планы)", font=("Arial", 16))
        label.pack(pady=20, anchor="w" )

        btn = ttk.Button(parent, text="Создать новый RoadMap")
        btn.pack(pady=20, anchor="w") 


    def drow(self):
        style = ttk.Style()
        style.configure("TNotebook.Tab", font=("Arial", 14, "bold"), padding=[20, 10])

        style.configure("TButton", font=("Arial", 12))
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=BOTH, expand=True)

        tab1 = ttk.Frame(notebook)
        tab2 = ttk.Frame(notebook)

        self.calendar(tab1)
        self.roadmap(tab2)

        notebook.add(tab1, text="🗓️Адвент-календарь & Трекер")
        notebook.add(tab2, text="🗺️RoadMaps / Карты развития")

          
             


if __name__ == "__main__":
    Window()
