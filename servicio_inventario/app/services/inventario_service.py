from pymongo import MongoClient
from bson import ObjectId

class InventarioService:
    def __init__(self, mongo_uri: str = None, db_name: str = "CETI_ALMACEN", coll_name: str = "inventario"):
        mongo_uri = mongo_uri or "mongodb://root:root@mongo:27017/CETI_ALMACEN?authSource=admin"
        self.client = MongoClient(mongo_uri)
        self.db = self.client[db_name]
        self.col = self.db[coll_name]

    def _doc_to_dict(self, d):
        numeros_serie = d.get("numeros_serie")
        if not isinstance(numeros_serie, list):
            if numeros_serie is None:
                numeros_serie = []
            else:
                numeros_serie = [str(numeros_serie)]
        else:
            numeros_serie = [str(x) for x in numeros_serie]
        return {
            "id": str(d["_id"]),
            "nombre": d.get("nombre", ""),
            "categoria": d.get("categoria", ""),
            "descripcion": d.get("descripcion", ""),
            "cantidad": int(d.get("cantidad", 0)),
            "unidad": d.get("unidad", ""),
            "numerado": bool(d.get("numerado", False)),
            "numeros_serie": numeros_serie,
            "ubicacion": d.get("ubicacion", ""),
            "valor_aproximado_unitario": float(d.get("valor_aproximado_unitario", 0)),
            "estado": d.get("estado", ""),
            "fecha_actualizacion": str(d.get("fecha_actualizacion", ""))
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

    def create(self, nombre, categoria, descripcion, cantidad, unidad, numerado, numeros_serie, ubicacion, valor_aproximado_unitario, estado, fecha_actualizacion):
        doc = {
            "nombre": nombre,
            "categoria": categoria,
            "descripcion": descripcion,
            "cantidad": cantidad,
            "unidad": unidad,
            "numerado": numerado,
            "numeros_serie": numeros_serie,
            "ubicacion": ubicacion,
            "valor_aproximado_unitario": valor_aproximado_unitario,
            "estado": estado,
            "fecha_actualizacion": fecha_actualizacion
        }
        res = self.col.insert_one(doc)
        created = self.col.find_one({"_id": res.inserted_id})
        return self._doc_to_dict(created)

    def update(self, id_str, nombre, categoria, descripcion, cantidad, unidad, numerado, numeros_serie, ubicacion, valor_aproximado_unitario, estado, fecha_actualizacion):
        try:
            oid = ObjectId(id_str)
        except Exception:
            return None
        self.col.update_one({"_id": oid}, {"$set": {
            "nombre": nombre,
            "categoria": categoria,
            "descripcion": descripcion,
            "cantidad": cantidad,
            "unidad": unidad,
            "numerado": numerado,
            "numeros_serie": numeros_serie,
            "ubicacion": ubicacion,
            "valor_aproximado_unitario": valor_aproximado_unitario,
            "estado": estado,
            "fecha_actualizacion": fecha_actualizacion
        }})
        doc = self.col.find_one({"_id": oid})
        return self._doc_to_dict(doc) if doc else None

    def delete(self, id_str: str):
        try:
            oid = ObjectId(id_str)
        except Exception:
            return 0
        res = self.col.delete_one({"_id": oid})
        return res.deleted_count