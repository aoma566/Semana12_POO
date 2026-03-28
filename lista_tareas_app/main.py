import tkinter as tk
from servicios.servicios import TareaServicio
from ui.app_tkinter import AppTkinter

if __name__ == "__main__":
    root = tk.Tk()
    servicio = TareaServicio()
    app = AppTkinter(root, servicio)
    root.mainloop()