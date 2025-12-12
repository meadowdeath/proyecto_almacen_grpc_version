from pymongo import MongoClient
from bson import ObjectId

# Servicio para manejar la lógica de los reportes
class ReporteService:
    def __init__(self, mongo_uri: str = None, db_name: str = "CETI_ALMACEN", coll_name: str = "reportes"):
        mongo_uri = mongo_uri or "mongodb://root:root@mongo:27017/CETI_ALMACEN?authSource=admin"
        self.client = MongoClient(mongo_uri)
        self.db = self.client[db_name]
        self.col = self.db[coll_name]

    def _doc_to_dict(self, d):
        def clean_deudores(lst):
            return [
                {
                    "registro": str(x.get("registro", "")),
                    "nombre": str(x.get("nombre", ""))
                } for x in lst or []
            ]
        def clean_materiales(lst):
            return [
                {
                    "nombre": str(x.get("nombre", "")),
                    "cantidad": int(x.get("cantidad", 0))
                } for x in lst or []
            ]
        def clean_penalizacion(lst):
            return [
                {
                    "nombre": str(x.get("nombre", "")),
                    "cantidad": int(x.get("cantidad", 0))
                } for x in lst or []
            ]
        return {
            "id": str(d["_id"]),
            "identificador_reporte": d.get("identificador_reporte", ""),
            "fecha_adeudo": str(d.get("fecha_adeudo", "")),
            "deudores": clean_deudores(d.get("deudores", [])),
            "materiales": clean_materiales(d.get("materiales", [])),
            "penalizacion": clean_penalizacion(d.get("penalizacion", [])),
            "tiempo_transcurrido_dias": int(d.get("tiempo_transcurrido_dias", 0))
        }

    def list(self, page: int = 0, page_size: int = 10):
        cursor = self.col.find().skip(page * page_size).limit(page_size)
        return [self._doc_to_dict(d) for d in cursor]

    def get(self, id_str: str):
        try:
            oid = ObjectId(id_str)
        except Exception:
            return None
        doc = self.col.find_one({"_id": oid})
        return self._doc_to_dict(doc) if doc else None

    def create(self, identificador_reporte: str, fecha_adeudo: str, deudores: list, materiales: list, penalizacion: list, tiempo_transcurrido_dias: int):
        doc = {
            "identificador_reporte": identificador_reporte,
            "fecha_adeudo": fecha_adeudo,
            "deudores": deudores,
            "materiales": materiales,
            "penalizacion": penalizacion,
            "tiempo_transcurrido_dias": tiempo_transcurrido_dias
        }
        res = self.col.insert_one(doc)
        created = self.col.find_one({"_id": res.inserted_id})
        return self._doc_to_dict(created)

    def update(self, id_str: str, identificador_reporte: str, fecha_adeudo: str, deudores: list, materiales: list, penalizacion: list, tiempo_transcurrido_dias: int):
        try:
            oid = ObjectId(id_str)
        except Exception:
            return None
        self.col.update_one(
            {"_id": oid},
            {"$set": {
                "identificador_reporte": identificador_reporte,
                "fecha_adeudo": fecha_adeudo,
                "deudores": deudores,
                "materiales": materiales,
                "penalizacion": penalizacion,
                "tiempo_transcurrido_dias": tiempo_transcurrido_dias
            }}
        )
        doc = self.col.find_one({"_id": oid})
        return self._doc_to_dict(doc) if doc else None

    def delete(self, id_str: str):
        try:
            oid = ObjectId(id_str)
        except Exception:
            return 0
        res = self.col.delete_one({"_id": oid})
        return res.deleted_count