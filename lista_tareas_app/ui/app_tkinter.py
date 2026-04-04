import tkinter as tk
from tkinter import messagebox


class AppTkinter:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Lista de Tareas")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        titulo = tk.Label(root, text="Lista de Tareas", font=("Arial", 16, "bold"))
        titulo.pack(pady=10)

        self.entry_tarea = tk.Entry(root, width=40, font=("Arial", 12))
        self.entry_tarea.pack(pady=10)
        self.entry_tarea.focus()

        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=5)

        self.btn_agregar = tk.Button(
            frame_botones,
            text="Añadir Tarea",
            width=15,
            command=self.agregar_tarea
        )
        self.btn_agregar.grid(row=0, column=0, padx=5)

        self.btn_completar = tk.Button(
            frame_botones,
            text="Marcar Completada",
            width=15,
            command=self.completar_tarea
        )
        self.btn_completar.grid(row=0, column=1, padx=5)

        self.btn_eliminar = tk.Button(
            frame_botones,
            text="Eliminar",
            width=15,
            command=self.eliminar_tarea
        )
        self.btn_eliminar.grid(row=0, column=2, padx=5)

        self.lista_tareas = tk.Listbox(root, width=55, height=12, font=("Arial", 11))
        self.lista_tareas.pack(pady=15)

        self.lbl_atajos = tk.Label(
            root,
            text="Atajos: Enter = Añadir | C = Completar | Delete/D = Eliminar | Esc = Cerrar",
            font=("Arial", 9),
            fg="gray"
        )
        self.lbl_atajos.pack(pady=5)

        # Eventos de teclado y mouse
        self.entry_tarea.bind("<Return>", self.agregar_tarea_evento)
        self.root.bind("c", self.completar_tarea_evento)
        self.root.bind("C", self.completar_tarea_evento)
        self.root.bind("<Delete>", self.eliminar_tarea_evento)
        self.root.bind("d", self.eliminar_tarea_evento)
        self.root.bind("D", self.eliminar_tarea_evento)
        self.root.bind("<Escape>", self.cerrar_app)

        # Doble clic en la lista para completar
        self.lista_tareas.bind("<Double-1>", self.completar_tarea_evento)

    def actualizar_lista(self):
        self.lista_tareas.delete(0, tk.END)

        for tarea in self.servicio.listar_tareas():
            if tarea.estado_completado:
                texto = f"{tarea.id}. {tarea.descripcion} [Hecho]"
            else:
                texto = f"{tarea.id}. {tarea.descripcion} [Pendiente]"

            self.lista_tareas.insert(tk.END, texto)

    def agregar_tarea(self):
        descripcion = self.entry_tarea.get()

        if self.servicio.agregar_tarea(descripcion):
            self.entry_tarea.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Debe ingresar una tarea.")

    def completar_tarea(self):
        seleccion = self.lista_tareas.curselection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Seleccione una tarea para completar.")
            return

        indice = seleccion[0]
        self.servicio.completar_tarea(indice)
        self.actualizar_lista()

    def eliminar_tarea(self):
        seleccion = self.lista_tareas.curselection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Seleccione una tarea para eliminar.")
            return

        indice = seleccion[0]
        self.servicio.eliminar_tarea(indice)
        self.actualizar_lista()

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def completar_tarea_evento(self, event):
        self.completar_tarea()

    def eliminar_tarea_evento(self, event):
        self.eliminar_tarea()

    def cerrar_app(self, event):
        self.root.destroy()