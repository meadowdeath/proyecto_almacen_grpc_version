import os
from concurrent import futures
import grpc
from app.services.inventario_servicer import InventarioServicer
from app.protos import inventario_pb2_grpc

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    inventario_pb2_grpc.add_InventarioServicer_to_server(InventarioServicer(), server)
    port = os.environ.get("GRPC_PORT", "50051")
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"gRPC server listening on {port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()