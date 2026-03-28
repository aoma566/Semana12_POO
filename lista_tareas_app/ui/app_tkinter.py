import tkinter as tk
from tkinter import messagebox

class AppTkinter:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Lista de Tareas")

        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        self.btn_agregar = tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea)
        self.btn_agregar.pack()

        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=10)

        self.btn_completar = tk.Button(root, text="Marcar Completada", command=self.completar_tarea)
        self.btn_completar.pack()

        self.btn_eliminar = tk.Button(root, text="Eliminar", command=self.eliminar_tarea)
        self.btn_eliminar.pack()

        # Evento teclado (Enter)
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # Evento doble clic
        self.lista.bind("<Double-1>", self.completar_tarea_evento)

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for tarea in self.servicio.listar_tareas():
            texto = tarea.descripcion
            if tarea.completada:
                texto += " ✔"
            self.lista.insert(tk.END, texto)

    def agregar_tarea(self):
        texto = self.entry.get()
        if texto:
            self.servicio.agregar_tarea(texto)
            self.entry.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Escribe una tarea")

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def completar_tarea(self):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.completar_tarea(seleccion[0])
            self.actualizar_lista()

    def completar_tarea_evento(self, event):
        self.completar_tarea()

    def eliminar_tarea(self):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.eliminar_tarea(seleccion[0])
            self.actualizar_lista()