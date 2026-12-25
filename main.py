import tkinter as tk

class Window:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Test Window")
        self.root.geometry("400x400")
        self.root.minsize(400, 400)
        self.root.maxsize(400, 400)
        self.root.attributes("-topmost", True)

s = Window()
s.root.mainloop()