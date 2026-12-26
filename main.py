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

        self.tabs()

        self.root.mainloop()


    def tabs(self):
        style = ttk.Style()
        style.configure("TNotebook.Tab", font=("Arial", 14, "bold"), padding=[20, 10])

        # добавить стилей для кнопки, сделать что бы выделялись при переключении вкладок
        style.configure("TButton", font=("Arial", 12), padding=[10, 5])
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=BOTH, expand=True)

        tab1 = ttk.Frame(notebook)
        tab2 = ttk.Frame(notebook)

        notebook.add(tab1, text="🗓️Адвент-календарь & Трекер")
        notebook.add(tab2, text="🗺️RoadMaps / Карты развития")

        btn1 = ttk.Button(tab1, text="Кнопка на первой вкладке")
        btn1.pack(padx=5, pady=20)  
        btn2 = ttk.Button(tab2, text="Кнопка на второй вкладке")
        btn2.pack(padx=25, pady=20)      


if __name__ == "__main__":
    Window()
