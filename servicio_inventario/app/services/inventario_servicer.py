from google.protobuf import empty_pb2
from app.protos import inventario_pb2, inventario_pb2_grpc
from .inventario_service import InventarioService
import grpc

class InventarioServicer(inventario_pb2_grpc.InventarioServicer):
    def __init__(self, service: InventarioService = None):
        self.service = service or InventarioService()

    def GetMaterial(self, request, context):
        item = self.service.get(request.id)
        if not item:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Material no encontrado")
            return inventario_pb2.Material()
        return self._dict_to_proto_material(item)

    def ListMaterials(self, request, context):
        items = self.service.list(page=request.page, page_size=request.page_size)
        resp = inventario_pb2.ListMaterialsResponse()
        for it in items:
            resp.materials.append(self._dict_to_proto_material(it))
        return resp

    def CreateMaterial(self, request, context):
        created = self.service.create(
            request.nombre,
            request.categoria,
            request.descripcion,
            request.cantidad,
            request.unidad,
            request.numerado,
            list(request.numeros_serie),
            request.ubicacion,
            request.valor_aproximado_unitario,
            request.estado,
            request.fecha_actualizacion
        )
        return self._dict_to_proto_material(created)

    def UpdateMaterial(self, request, context):
        updated = self.service.update(
            request.id,
            request.nombre,
            request.categoria,
            request.descripcion,
            request.cantidad,
            request.unidad,
            request.numerado,
            list(request.numeros_serie),
            request.ubicacion,
            request.valor_aproximado_unitario,
            request.estado,
            request.fecha_actualizacion
        )
        if not updated:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Material no encontrado o ID inválido")
            return inventario_pb2.Material()
        return self._dict_to_proto_material(updated)
    def _dict_to_proto_material(self, mat_dict):
        numeros_serie = mat_dict.get("numeros_serie", [])
        if not isinstance(numeros_serie, list):
            if numeros_serie is None:
                numeros_serie = []
            else:
                numeros_serie = [str(numeros_serie)]
        else:
            numeros_serie = [str(x) for x in numeros_serie]
        return inventario_pb2.Material(
            id=str(mat_dict.get("id", "")),
            nombre=str(mat_dict.get("nombre", "")),
            categoria=str(mat_dict.get("categoria", "")),
            descripcion=str(mat_dict.get("descripcion", "")),
            cantidad=int(mat_dict.get("cantidad", 0)),
            unidad=str(mat_dict.get("unidad", "")),
            numerado=bool(mat_dict.get("numerado", False)),
            numeros_serie=numeros_serie,
            ubicacion=str(mat_dict.get("ubicacion", "")),
            valor_aproximado_unitario=float(mat_dict.get("valor_aproximado_unitario", 0)),
            estado=str(mat_dict.get("estado", "")),
            fecha_actualizacion=str(mat_dict.get("fecha_actualizacion", ""))
        )

    def DeleteMaterial(self, request, context):
        deleted = self.service.delete(request.id)
        if deleted == 0:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Material no encontrado o ID inválido")
        return empty_pb2.Empty()