from modelos.visitante import Visitante

class VisitaServicio:
    def __init__(self):
        # Lista privada para encapsular los datos (No accesible directamente desde la UI)
        self._visitantes = []

    def registrar_visitante(self, cedula, nombre, motivo):
        # Validación básica de negocio: campos obligatorios
        if cedula and nombre and motivo:
            nuevo = Visitante(cedula, nombre, motivo)
            self._visitantes.append(nuevo)
            return True
        return False

    def eliminar_visitante(self, cedula):
        # Lógica para buscar y remover un objeto de la lista por su ID único (Cédula)
        for v in self._visitantes:
            if v.cedula == cedula:
                self._visitantes.remove(v)
                return True
        return False

    def listar_todos(self):
        # Retorna la colección de objetos para que la UI pueda iterarlos
        return self._visitantes