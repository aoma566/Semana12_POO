class Tarea:
    def __init__(self, id, descripcion):
        self.id = id
        self.descripcion = descripcion
        self.estado_completado = False

    def marcar_completada(self):
        self.estado_completado = True