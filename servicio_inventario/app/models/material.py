# Modelo de material

class Material:
    def __init__(self, nombre, categoria, descripcion, cantidad, unidad, numerado, numeros_serie=None, ubicacion=None, valor_aproximado=None, estado="Disponible"):
        self.nombre = nombre
        self.categoria = categoria
        self.descripcion = descripcion
        self.cantidad = cantidad
        self.unidad = unidad
        self.numerado = numerado
        self.numeros_serie = numeros_serie or []
        self.ubicacion = ubicacion
        self.valor_aproximado = valor_aproximado
        self.estado = estado

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "categoria": self.categoria,
            "descripcion": self.descripcion,
            "cantidad": self.cantidad,
            "unidad": self.unidad,
            "numerado": self.numerado,
            "numeros_serie": self.numeros_serie,
            "ubicacion": self.ubicacion,
            "valor_aproximado": self.valor_aproximado,
            "estado": self.estado
        }