# Modelo de reporte

class Reporte:
    def __init__(self, identificador_reporte, fecha_adeudo, deudores=None, materiales=None, penalizacion=None, tiempo_transcurrido_dias=0):
        self.identificador_reporte = identificador_reporte
        self.fecha_adeudo = fecha_adeudo
        self.deudores = deudores or []
        self.materiales = materiales or []
        self.penalizacion = penalizacion or []
        self.tiempo_transcurrido_dias = tiempo_transcurrido_dias

    def to_dict(self):
        return {
            "identificador_reporte": self.identificador_reporte,
            "fecha_adeudo": self.fecha_adeudo,
            "deudores": self.deudores,
            "materiales": self.materiales,
            "penalizacion": self.penalizacion,
            "tiempo_transcurrido_dias": self.tiempo_transcurrido_dias
        }