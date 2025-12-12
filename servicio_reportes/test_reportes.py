# test_reportes.py
import grpc
from app.protos import reporte_pb2, reporte_pb2_grpc

def main():
    target = '127.0.0.1:3003'
    channel = grpc.insecure_channel(target)
    stub = reporte_pb2_grpc.ReporteServiceStub(channel)
    req = reporte_pb2.ListReportesRequest(page=0, page_size=10)
    try:
        resp = stub.ListReportes(req, timeout=5)
        print('Respuesta recibida:', resp)
    except Exception as e:
        print('ERROR al llamar ListReportes:', type(e).__name__, e)

if __name__ == '__main__':
    main()