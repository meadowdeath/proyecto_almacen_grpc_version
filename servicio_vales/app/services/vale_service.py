from pymongo import MongoClient
from bson import ObjectId

# Servicio para manejar la lógica de los vales
class ValeService:
    def __init__(self, mongo_uri: str = None, db_name: str = "CETI_ALMACEN", coll_name: str = "vales"):
        mongo_uri = mongo_uri or "mongodb://root:root@mongo:27017/CETI_ALMACEN?authSource=admin"
        self.client = MongoClient(mongo_uri)
        self.db = self.client[db_name]
        self.col = self.db[coll_name]

    def _doc_to_dict(self, d):
        # Convierte los materiales y alumno a dicts compatibles con el proto
        materiales = []
        for m in d.get("materiales", []):
            numeros_serie = m.get("numeros_serie")
            if numeros_serie is None:
                numeros_serie = []
            materiales.append({
                "nombre": m.get("nombre", ""),
                "cantidad": int(m.get("cantidad", 0)),
                "numerado": bool(m.get("numerado", False)),
                "numeros_serie": numeros_serie
            })
        alumno = d.get("alumno", {})
        alumno_dict = {
            "nombre": alumno.get("nombre", ""),
            "carrera": alumno.get("carrera", ""),
            "registro": alumno.get("registro", ""),
            "grado": int(alumno.get("grado", 0)),
            "grupo": alumno.get("grupo", "")
        } if alumno else None
        return {
            "id": str(d["_id"]),
            "identificador_vale": d.get("identificador_vale", ""),
            "fecha_prestamo": d.get("fecha_prestamo", ""),
            "hora_salida": d.get("hora_salida", ""),
            "hora_regreso": d.get("hora_regreso", ""),
            "materiales": materiales,
            "alumno": alumno_dict,
            "profesor": d.get("profesor", "")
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

    def create(self, identificador_vale, fecha_prestamo, hora_salida, hora_regreso, materiales, alumno, profesor):
        doc = {
            "identificador_vale": identificador_vale,
            "fecha_prestamo": fecha_prestamo,
            "hora_salida": hora_salida,
            "hora_regreso": hora_regreso,
            "materiales": materiales,
            "alumno": alumno,
            "profesor": profesor
        }
        res = self.col.insert_one(doc)
        created = self.col.find_one({"_id": res.inserted_id})
        return self._doc_to_dict(created)

    def update(self, id_str, identificador_vale, fecha_prestamo, hora_salida, hora_regreso, materiales, alumno, profesor):
        try:
            oid = ObjectId(id_str)
        except Exception:
            return None
        self.col.update_one(
            {"_id": oid},
            {"$set": {
                "identificador_vale": identificador_vale,
                "fecha_prestamo": fecha_prestamo,
                "hora_salida": hora_salida,
                "hora_regreso": hora_regreso,
                "materiales": materiales,
                "alumno": alumno,
                "profesor": profesor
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