from google.protobuf import empty_pb2
from app.protos import reporte_pb2, reporte_pb2_grpc
from .reporte_service import ReporteService
import grpc

class ReporteServicer(reporte_pb2_grpc.ReporteServiceServicer):
    def __init__(self, service: ReporteService = None):
        self.service = service or ReporteService()

    # Methods must match the names generated in reporte_pb2_grpc.py
    def GetReporte(self, request, context):
        reporte = self.service.get(request.id)
        if not reporte:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Reporte no encontrado")
            return reporte_pb2.Reporte()
        return self._dict_to_proto_reporte(reporte)

    def ListReportes(self, request, context):
        reportes = self.service.list(page=request.page, page_size=request.page_size)
        resp = reporte_pb2.ListReportesResponse()
        for rep in reportes:
            resp.reportes.append(self._dict_to_proto_reporte(rep))
        return resp

    def CreateReporte(self, request, context):
        deudores = [
            {"registro": d.registro, "nombre": d.nombre} for d in request.deudores
        ]
        materiales = [
            {"nombre": m.nombre, "cantidad": m.cantidad} for m in request.materiales
        ]
        penalizacion = [
            {"nombre": p.nombre, "cantidad": p.cantidad} for p in request.penalizacion
        ]
        creado = self.service.create(
            request.identificador_reporte,
            request.fecha_adeudo,
            deudores,
            materiales,
            penalizacion,
            request.tiempo_transcurrido_dias
        )
        return self._dict_to_proto_reporte(creado)

    def UpdateReporte(self, request, context):
        deudores = [
            {"registro": d.registro, "nombre": d.nombre} for d in request.deudores
        ]
        materiales = [
            {"nombre": m.nombre, "cantidad": m.cantidad} for m in request.materiales
        ]
        penalizacion = [
            {"nombre": p.nombre, "cantidad": p.cantidad} for p in request.penalizacion
        ]
        actualizado = self.service.update(
            request.id,
            request.identificador_reporte,
            request.fecha_adeudo,
            deudores,
            materiales,
            penalizacion,
            request.tiempo_transcurrido_dias
        )
        if not actualizado:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Reporte no encontrado o ID inválido")
            return reporte_pb2.Reporte()
        return self._dict_to_proto_reporte(actualizado)
    def _dict_to_proto_reporte(self, rep_dict):
        deudores = [
            reporte_pb2.Deudor(
                registro=str(d.get("registro", "")),
                nombre=str(d.get("nombre", ""))
            ) for d in rep_dict.get("deudores", [])
        ]
        materiales = [
            reporte_pb2.MaterialReporte(
                nombre=str(m.get("nombre", "")),
                cantidad=int(m.get("cantidad", 0))
            ) for m in rep_dict.get("materiales", [])
        ]
        penalizacion = [
            reporte_pb2.Penalizacion(
                nombre=str(p.get("nombre", "")),
                cantidad=int(p.get("cantidad", 0))
            ) for p in rep_dict.get("penalizacion", [])
        ]
        return reporte_pb2.Reporte(
            id=str(rep_dict.get("id", "")),
            identificador_reporte=str(rep_dict.get("identificador_reporte", "")),
            fecha_adeudo=str(rep_dict.get("fecha_adeudo", "")),
            deudores=deudores,
            materiales=materiales,
            penalizacion=penalizacion,
            tiempo_transcurrido_dias=int(rep_dict.get("tiempo_transcurrido_dias", 0))
        )

    def DeleteReporte(self, request, context):
        eliminado = self.service.delete(request.id)
        if eliminado == 0:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Reporte no encontrado o ID inválido")
        return empty_pb2.Empty()