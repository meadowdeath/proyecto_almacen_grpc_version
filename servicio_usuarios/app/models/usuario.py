# Modelo de usuario (opcional para estructurar datos)

class Usuario:
    def __init__(self, nombre, apellidos, tipo, nivel, registro, correo, grado=None, grupo=None, deudor=False):
        self.nombre = nombre
        self.apellidos = apellidos
        self.tipo = tipo
        self.nivel = nivel
        self.registro = registro
        self.correo = correo
        self.grado = grado
        self.grupo = grupo
        self.deudor = deudor

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "apellidos": self.apellidos,
            "tipo": self.tipo,
            "nivel": self.nivel,
            "registro": self.registro,
            "correo": self.correo,
            "grado": self.grado,
            "grupo": self.grupo,
            "deudor": self.deudor
        }