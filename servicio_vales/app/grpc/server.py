import os
from concurrent import futures
import grpc
from app.services.vale_servicer import ValeServicer
from app.protos import vale_pb2_grpc

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    vale_pb2_grpc.add_ValeServiceServicer_to_server(ValeServicer(), server)
    port = os.environ.get("GRPC_PORT", "50051")
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"gRPC server for Vales listening on {port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()