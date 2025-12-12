import os
from concurrent import futures
import grpc
from app.services.reporte_servicer import ReporteServicer
from app.protos import reporte_pb2_grpc

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    reporte_pb2_grpc.add_ReporteServiceServicer_to_server(ReporteServicer(), server)
    port = os.environ.get("GRPC_PORT", "50051")
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"gRPC server for Reportes listening on {port}")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()