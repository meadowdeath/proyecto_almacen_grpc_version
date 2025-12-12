from google.protobuf import empty_pb2
from app.protos import vale_pb2, vale_pb2_grpc
from .vale_service import ValeService
import grpc

class ValeServicer(vale_pb2_grpc.ValeServiceServicer):
    def __init__(self, service: ValeService = None):
        self.service = service or ValeService()

    # Methods must match generated names in vale_pb2_grpc.py
    def GetVale(self, request, context):
        vale = self.service.get(request.id)
        if not vale:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Vale no encontrado")
            return vale_pb2.Vale()
        return self._dict_to_proto_vale(vale)

    def ListVales(self, request, context):
        vales = self.service.list(page=request.page, page_size=request.page_size)
        resp = vale_pb2.ListValesResponse()
        for v in vales:
            resp.vales.append(self._dict_to_proto_vale(v))
        return resp

    def CreateVale(self, request, context):
        materiales = [
            {
                "nombre": m.nombre,
                "cantidad": m.cantidad,
                "numerado": m.numerado,
                "numeros_serie": list(m.numeros_serie)
            } for m in request.materiales
        ]
        alumno = {
            "nombre": request.alumno.nombre,
            "carrera": request.alumno.carrera,
            "registro": request.alumno.registro,
            "grado": request.alumno.grado,
            "grupo": request.alumno.grupo
        } if request.HasField("alumno") else None
        creado = self.service.create(
            request.identificador_vale,
            request.fecha_prestamo,
            request.hora_salida,
            request.hora_regreso,
            materiales,
            alumno,
            request.profesor
        )
        return self._dict_to_proto_vale(creado)

    def UpdateVale(self, request, context):
        materiales = [
            {
                "nombre": m.nombre,
                "cantidad": m.cantidad,
                "numerado": m.numerado,
                "numeros_serie": list(m.numeros_serie)
            } for m in request.materiales
        ]
        alumno = {
            "nombre": request.alumno.nombre,
            "carrera": request.alumno.carrera,
            "registro": request.alumno.registro,
            "grado": request.alumno.grado,
            "grupo": request.alumno.grupo
        } if request.HasField("alumno") else None
        actualizado = self.service.update(
            request.id,
            request.identificador_vale,
            request.fecha_prestamo,
            request.hora_salida,
            request.hora_regreso,
            materiales,
            alumno,
            request.profesor
        )
        if not actualizado:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Vale no encontrado o ID inválido")
            return vale_pb2.Vale()
        return self._dict_to_proto_vale(actualizado)
    def _dict_to_proto_vale(self, vale_dict):
        materiales = []
        for m in vale_dict.get("materiales", []):
            nombre = str(m.get("nombre", ""))
            cantidad = int(m.get("cantidad", 0))
            numerado = bool(m.get("numerado", False))
            numeros_serie = m.get("numeros_serie")
            if not isinstance(numeros_serie, list):
                if numeros_serie is None:
                    numeros_serie = []
                else:
                    numeros_serie = [str(numeros_serie)]
            else:
                numeros_serie = [str(x) for x in numeros_serie]
            materiales.append(vale_pb2.Material(
                nombre=nombre,
                cantidad=cantidad,
                numerado=numerado,
                numeros_serie=numeros_serie
            ))
        alumno = vale_dict.get("alumno")
        alumno_msg = None
        if alumno:
            alumno_msg = vale_pb2.Alumno(
                nombre=str(alumno.get("nombre", "")),
                carrera=str(alumno.get("carrera", "")),
                registro=str(alumno.get("registro", "")),
                grado=int(alumno.get("grado", 0)),
                grupo=str(alumno.get("grupo", ""))
            )
        return vale_pb2.Vale(
            id=str(vale_dict.get("id", "")),
            identificador_vale=str(vale_dict.get("identificador_vale", "")),
            fecha_prestamo=str(vale_dict.get("fecha_prestamo", "")),
            hora_salida=str(vale_dict.get("hora_salida", "")),
            hora_regreso=str(vale_dict.get("hora_regreso", "")),
            materiales=materiales,
            alumno=alumno_msg if alumno_msg else None,
            profesor=str(vale_dict.get("profesor", ""))
        )

    def DeleteVale(self, request, context):
        eliminado = self.service.delete(request.id)
        if eliminado == 0:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Vale no encontrado o ID inválido")
        return empty_pb2.Empty()