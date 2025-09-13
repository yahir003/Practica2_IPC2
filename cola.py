class Nodo:
    def __init__(self, nombre, edad, especialidad, tiempo):
        self.nombre = nombre
        self.edad = edad
        self.especialidad = especialidad
        self.tiempo = tiempo
        self.siguiente = None

class Cola:
    def __init__(self):
        self.frente = None
        self.final = None

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, nombre, edad, especialidad, tiempo):
        nuevo = Nodo(nombre, edad, especialidad, tiempo)
        if self.final:
            self.final.siguiente = nuevo
        self.final = nuevo
        if self.frente is None:
            self.frente = nuevo

    def desencolar(self):
        if self.esta_vacia():
            return None
        nodo = self.frente
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        return nodo

def tiempo_especialidad(especialidad):
    if especialidad == "Medicina General":
        return 10
    elif especialidad == "Pediatría":
        return 15
    elif especialidad == "Ginecología":
        return 20
    elif especialidad == "Dermatología":
        return 25
    return 0
