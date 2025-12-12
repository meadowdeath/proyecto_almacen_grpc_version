from pymongo import MongoClient
from bson import ObjectId

# Servicio para manejar la lógica de los usuarios
class UsuarioService:
    def __init__(self, mongo_uri: str = None, db_name: str = "CETI_ALMACEN", coll_name: str = "usuarios"):
        mongo_uri = mongo_uri or "mongodb://root:root@mongo:27017/CETI_ALMACEN?authSource=admin"
        self.client = MongoClient(mongo_uri)
        self.db = self.client[db_name]
        self.col = self.db[coll_name]

    def _doc_to_dict(self, d):
        return {
            "id": str(d["_id"]),
            "nombre": d.get("nombre", ""),
            "apellidos": d.get("apellidos", ""),
            "tipo": d.get("tipo", ""),
            "nivel": d.get("nivel", ""),
            "registro": d.get("registro", ""),
            "correo": d.get("correo", ""),
            "grado": int(d.get("grado", 0)) if d.get("grado") is not None else 0,
            "grupo": d.get("grupo", ""),
            "deudor": bool(d.get("deudor", False)),
            "fecha_registro": str(d.get("fecha_registro", ""))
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

    def create(self, nombre, apellidos, tipo, nivel, registro, correo, grado, grupo, deudor, fecha_registro):
        doc = {
            "nombre": nombre,
            "apellidos": apellidos,
            "tipo": tipo,
            "nivel": nivel,
            "registro": registro,
            "correo": correo,
            "grado": grado,
            "grupo": grupo,
            "deudor": deudor,
            "fecha_registro": fecha_registro
        }
        res = self.col.insert_one(doc)
        created = self.col.find_one({"_id": res.inserted_id})
        return self._doc_to_dict(created)

    def update(self, id_str, nombre, apellidos, tipo, nivel, registro, correo, grado, grupo, deudor, fecha_registro):
        try:
            oid = ObjectId(id_str)
        except Exception:
            return None
        self.col.update_one(
            {"_id": oid},
            {"$set": {
                "nombre": nombre,
                "apellidos": apellidos,
                "tipo": tipo,
                "nivel": nivel,
                "registro": registro,
                "correo": correo,
                "grado": grado,
                "grupo": grupo,
                "deudor": deudor,
                "fecha_registro": fecha_registro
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