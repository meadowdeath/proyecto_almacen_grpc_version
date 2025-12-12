from google.protobuf import empty_pb2
from app.protos import usuario_pb2, usuario_pb2_grpc
from .usuario_service import UsuarioService
import grpc

class UsuarioServicer(usuario_pb2_grpc.UsuarioServiceServicer):
    def __init__(self, service: UsuarioService = None):
        self.service = service or UsuarioService()

    # Methods must match generated names in usuario_pb2_grpc.py
    def GetUsuario(self, request, context):
        usuario = self.service.get(request.id)
        if not usuario:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Usuario no encontrado")
            return usuario_pb2.Usuario()
        return self._dict_to_proto_usuario(usuario)

    def ListUsuarios(self, request, context):
        usuarios = self.service.list(page=request.page, page_size=request.page_size)
        resp = usuario_pb2.ListUsuariosResponse()
        for u in usuarios:
            resp.usuarios.append(self._dict_to_proto_usuario(u))
        return resp

    def CreateUsuario(self, request, context):
        creado = self.service.create(
            request.nombre,
            request.apellidos,
            request.tipo,
            request.nivel,
            request.registro,
            request.correo,
            request.grado,
            request.grupo,
            request.deudor,
            request.fecha_registro
        )
        return self._dict_to_proto_usuario(creado)

    def UpdateUsuario(self, request, context):
        actualizado = self.service.update(
            request.id,
            request.nombre,
            request.apellidos,
            request.tipo,
            request.nivel,
            request.registro,
            request.correo,
            request.grado,
            request.grupo,
            request.deudor,
            request.fecha_registro
        )
        if not actualizado:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Usuario no encontrado o ID inválido")
            return usuario_pb2.Usuario()
        return self._dict_to_proto_usuario(actualizado)
    def _dict_to_proto_usuario(self, usuario_dict):
        return usuario_pb2.Usuario(
            id=str(usuario_dict.get("id", "")),
            nombre=str(usuario_dict.get("nombre", "")),
            apellidos=str(usuario_dict.get("apellidos", "")),
            tipo=str(usuario_dict.get("tipo", "")),
            nivel=str(usuario_dict.get("nivel", "")),
            registro=str(usuario_dict.get("registro", "")),
            correo=str(usuario_dict.get("correo", "")),
            grado=int(usuario_dict.get("grado", 0)),
            grupo=str(usuario_dict.get("grupo", "")),
            deudor=bool(usuario_dict.get("deudor", False)),
            fecha_registro=str(usuario_dict.get("fecha_registro", ""))
        )

    def DeleteUsuario(self, request, context):
        eliminado = self.service.delete(request.id)
        if eliminado == 0:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Usuario no encontrado o ID inválido")
        return empty_pb2.Empty()