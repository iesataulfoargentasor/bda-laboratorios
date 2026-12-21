"""Índice derivado de opiniones ficticias. Los experimentos usan colecciones separadas."""
from functools import lru_cache
from hashlib import sha256
from math import isclose
from pathlib import Path
from shutil import copyfile
from statistics import median
from time import perf_counter
import os
import sys

from pymongo import MongoClient
from qdrant_client import QdrantClient, models
from datos_opiniones import CASOS, base, escala

MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
REVISION = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
DIM = 384
TERMINOS = ("descansar", "aparcamiento", "limpieza")
CAMBIO = "Dormimos de maravilla, pero el aparcamiento nos salió carísimo."


@lru_cache(maxsize=1)
def modelo():
    from sentence_transformers import SentenceTransformer
    ruta = os.getenv("BDA_MODELO_LOCAL")  # Para probar la misma revisión sin red.
    if ruta:
        return SentenceTransformer(ruta, device="cpu", local_files_only=True)
    opciones = dict(revision=REVISION, device="cpu")
    try:
        return SentenceTransformer(MODELO, local_files_only=True, **opciones)
    except (OSError, ValueError):
        print("Primera descarga del modelo multilingüe. Conserva la conexión.", flush=True)
        return SentenceTransformer(MODELO, **opciones)


def codificar(textos):
    if not textos:
        return []
    return modelo().encode(textos, normalize_embeddings=True, batch_size=32,
                           show_progress_bar=False).tolist()


def payload(doc):
    datos = {k: doc[k] for k in ("id", "texto", "hotel", "fecha", "canal")}
    return dict(datos, huella=sha256(datos["texto"].encode("utf-8")).hexdigest(),
                modelo=MODELO, revision=REVISION)


def metricas(ids, relevantes, k=3):
    """Las plazas sin cubrir puntúan cero. Las etiquetas se fijan antes de buscar."""
    if k < 1 or not relevantes:
        raise ValueError("Se necesita k positivo y al menos un relevante")
    aciertos = len(set(ids[:k]).intersection(relevantes))
    return {"P@k": aciertos / k, "R@k": aciertos / len(set(relevantes))}


class Laboratorio:
    def __init__(self, grupo="base", *, mongo=None, q=None):
        if grupo not in ("base", "incidencia", "escala", "reconstruccion"):
            raise ValueError("Usa una de las colecciones del laboratorio")
        self.grupo = grupo
        self.mongo = mongo if mongo is not None else MongoClient(
            "mongodb://mongo:27017", serverSelectionTimeoutMS=8000)
        self.q = q if q is not None else QdrantClient(url="http://qdrant:6333", timeout=60)
        sufijo = "" if grupo == "base" else "_" + grupo
        origen = "_incidencia" if grupo == "reconstruccion" else sufijo
        self.docs = self.mongo.hotel["opiniones_vectoriales" + origen]
        self.nombre = "bda_opiniones" + sufijo
        if not self.q.collection_exists(self.nombre):
            self.q.create_collection(self.nombre, vectors_config=models.VectorParams(
                size=DIM, distance=models.Distance.COSINE))
        conf = self.q.get_collection(self.nombre).config.params.vectors
        if conf.size != DIM or conf.distance != models.Distance.COSINE:
            raise ValueError("La colección tiene otra dimensión o distancia. Revisa su configuración.")

    def preparar(self, n=3000):
        """Carga inicial idempotente. Nunca sustituye una opinión ya editada."""
        if self.grupo == "reconstruccion":
            raise ValueError("La reconstrucción lee el origen conservado")
        lote = escala(n) if self.grupo == "escala" else base()
        self.docs.create_index("id", unique=True)
        for doc in lote:
            self.docs.update_one({"id": doc["id"]}, {"$setOnInsert": doc}, upsert=True)
        return self.sincronizar()

    def origen(self):
        return {d["id"]: d for d in self.docs.find({}, {"_id": 0}).sort("id", 1)}

    def puntos(self):
        puntos, offset = {}, None
        while True:
            pagina, offset = self.q.scroll(self.nombre, limit=128, offset=offset,
                                          with_payload=True, with_vectors=False)
            puntos.update({p.id: p.payload for p in pagina})
            if offset is None:
                return puntos

    def auditar(self):
        origen, indice = self.origen(), self.puntos()
        comunes = origen.keys() & indice.keys()
        return {"faltan": sorted(origen.keys() - indice.keys()),
                "sobran": sorted(indice.keys() - origen.keys()),
                "desactualizados": sorted(i for i in comunes if payload(origen[i]) != indice[i])}

    def indexar(self, docs):
        for inicio in range(0, len(docs), 64):
            bloque = docs[inicio:inicio + 64]
            vectores = codificar([d["texto"] for d in bloque])
            self.q.upsert(self.nombre, points=[
                models.PointStruct(id=d["id"], vector=v, payload=payload(d))
                for d, v in zip(bloque, vectores, strict=True)], wait=True)

    def sincronizar(self, retirar=False):
        inicio = perf_counter()
        cambios = self.auditar()
        ids = cambios["faltan"] + cambios["desactualizados"]
        docs = self.origen()
        self.indexar([docs[i] for i in ids])
        if retirar and cambios["sobran"]:
            if self.grupo != "incidencia" or cambios["sobran"] != [99]:
                raise ValueError("Solo se retira el punto simulado 99 de la copia de aula")
            self.q.delete(self.nombre, points_selector=models.PointIdsList(points=[99]), wait=True)
        return {"indexados": ids, "segundos": round(perf_counter()-inicio, 4)}

    def buscar(self, pregunta, k=3, hotel=None):
        filtro = None
        if hotel is not None:
            filtro = models.Filter(must=[models.FieldCondition(
                key="hotel", match=models.MatchValue(value=hotel))])
        return self.q.query_points(self.nombre, query=codificar([pregunta])[0],
                                   query_filter=filtro, limit=k, with_payload=True).points

    def evaluar(self, casos=CASOS):
        datos = self.origen()
        resultados = []
        for caso, palabra in zip(casos, TERMINOS, strict=True):
            literal = [i for i, d in datos.items() if palabra in d["texto"].casefold()][:3]
            sem = [p.id for p in self.buscar(caso["consulta"])]
            for modo, ids in (("literal", literal), ("vectorial", sem)):
                resultados.append(dict(consulta=caso["consulta"], metodo=modo,
                                        ids=ids, **metricas(ids, caso["relevantes"])))
        return resultados

    def simular(self):
        if self.grupo != "incidencia":
            raise ValueError("Utiliza la copia de incidencias")
        self.docs.replace_one({"id": 1}, base()[0], upsert=True)
        self.preparar()
        self.docs.update_one({"id": 1}, {"$set": {"texto": CAMBIO}})
        self.q.delete(self.nombre, points_selector=models.PointIdsList(points=[2]), wait=True)
        self.indexar([dict(base()[1], id=99)])
        return self.auditar()

    def reconstruir(self):
        """Recalcula todos los vectores en paralelo al índice de incidencias."""
        if self.grupo != "reconstruccion":
            raise ValueError("Usa la colección de reconstrucción")
        inicio = perf_counter()
        self.indexar(list(self.origen().values()))
        return {"segundos": round(perf_counter()-inicio, 4), "auditoria": self.auditar()}

    def medir(self, repeticiones=5):
        """Cronometra solo el servicio de búsqueda, con el vector ya calculado."""
        v = codificar([CASOS[0]["consulta"]])[0]
        def consulta():
            return self.q.query_points(self.nombre, query=v, limit=3, with_payload=True)
        consulta()
        ms = []
        for _ in range(repeticiones):
            inicio = perf_counter()
            consulta()
            ms.append(round((perf_counter()-inicio)*1000, 3))
        return {"puntos": self.q.count(self.nombre, exact=True).count,
                "ms": ms, "mediana_ms": median(ms)}


def comprobar(perfil, **clientes):
    if perfil == "ut3-vectorial":
        a = Laboratorio("incidencia", **clientes)
        antes = a.simular()
        print("Antes", antes)
        assert antes == {"faltan": [2], "sobran": [99], "desactualizados": [1]}
        print("Reparación", a.sincronizar(retirar=True))
        assert not any(a.auditar().values())
        b = Laboratorio("reconstruccion", **clientes)
        print("Reconstrucción", b.reconstruir())
        assert a.puntos() == b.puntos() and len(a.puntos()) == 24
        for caso in CASOS:
            x, y = a.buscar(caso["consulta"]), b.buscar(caso["consulta"])
            assert [i.id for i in x] == [i.id for i in y]
            assert all(isclose(i.score, j.score, abs_tol=1e-5) for i, j in zip(x, y))
    else:
        lab = Laboratorio(**clientes)
        lab.preparar()
        assert len(lab.origen()) == 24 and not any(lab.auditar().values())
        assert not lab.sincronizar()["indexados"]
        punto = lab.q.retrieve(lab.nombre, ids=[1], with_vectors=True)[0]
        assert len(punto.vector) == DIM and punto.payload == payload(base()[0])
        print("24 opiniones, 384 dimensiones, coseno. ID 1:", punto.payload["texto"])
        if perfil == "ut2-retrieval":
            resultados = lab.evaluar()
            assert resultados[0]["ids"] == [5]
            for fila in resultados:
                print(fila)
                if fila["metodo"] == "vectorial":
                    assert len(set(fila["ids"])) == 3
            filtrados = lab.buscar(CASOS[0]["consulta"], hotel="Laredo")
            assert len(filtrados) == 3 and all(p.payload["hotel"] == "Laredo" for p in filtrados)
    print("Comprobación correcta", perfil)


if __name__ == "__main__":
    perfil = sys.argv[1]
    if perfil == "preparar":
        for archivo in Path("/guias").glob("bda-*.ipynb"):
            if not Path(archivo.name).exists():
                copyfile(archivo, archivo.name)
        print("Preparando el modelo en CPU. La primera descarga ocupa unos 480 MB.", flush=True)
        assert len(codificar(["Prueba de aula"])[0]) == DIM
    else:
        comprobar(perfil)
