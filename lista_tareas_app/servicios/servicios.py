from modelos.tarea import Tarea


class TareaServicio:
    def __init__(self):
        self.tareas = []
        self.siguiente_id = 1

    def agregar_tarea(self, descripcion):
        descripcion = descripcion.strip()
        if descripcion:
            nueva_tarea = Tarea(self.siguiente_id, descripcion)
            self.tareas.append(nueva_tarea)
            self.siguiente_id += 1
            return True
        return False

    def listar_tareas(self):
        return self.tareas

    def completar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice].marcar_completada()
            return True
        return False

    def eliminar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            del self.tareas[indice]
            return True
        return False