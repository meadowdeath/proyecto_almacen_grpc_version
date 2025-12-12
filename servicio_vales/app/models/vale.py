# Modelo de vale

class Vale:
    def __init__(self, identificador_vale, fecha_prestamo, hora_salida, hora_regreso, materiales, alumno, profesor):
        self.identificador_vale = identificador_vale
        self.fecha_prestamo = fecha_prestamo
        self.hora_salida = hora_salida
        self.hora_regreso = hora_regreso
        self.materiales = materiales
        self.alumno = alumno
        self.profesor = profesor

    def to_dict(self):
        return {
            "identificador_vale": self.identificador_vale,
            "fecha_prestamo": self.fecha_prestamo,
            "hora_salida": self.hora_salida,
            "hora_regreso": self.hora_regreso,
            "materiales": self.materiales,
            "alumno": self.alumno,
            "profesor": self.profesor
        }