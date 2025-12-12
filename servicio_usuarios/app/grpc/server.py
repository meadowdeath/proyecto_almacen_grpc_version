import os
from concurrent import futures
import grpc
from app.services.usuario_servicer import UsuarioServicer
from app.protos import usuario_pb2_grpc

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    usuario_pb2_grpc.add_UsuarioServiceServicer_to_server(UsuarioServicer(), server)
    port = os.environ.get("GRPC_PORT", "50051")
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"gRPC server for Usuarios listening on {port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()