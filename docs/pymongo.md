# 2.9 · El parte desde JupyterLab

**¿Cómo enviarías a gerencia un resultado reproducible?**

[Preparación inicial](empezar.md) · [2.9 Python y MongoDB](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/pymongo/)

## Vídeo · ¿Podría repetirlo el siguiente turno?

Tu compañera de recepción tendrá que preparar mañana el parte de las ocho. Crea un cuaderno que pueda ejecutar desde cero para consultar las reservas y comprobar las noches de cada hotel.

<video controls playsinline preload="none" poster="../guia-pymongo-portada.jpg" aria-label="Práctica de PyMongo y JupyterLab para preparar el parte de gerencia" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-pymongo.mp4" type="video/mp4">
  <track kind="captions" src="../guia-pymongo.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

<a class="md-button md-button--primary" href="../parte-gerencia.ipynb" download="parte-gerencia.ipynb">Descargar cuaderno de partida</a>

[Descargar vídeo](guia-pymongo.mp4) · [Transcripción con tiempos](guia-pymongo.txt) · [Subtítulos](guia-pymongo.es.srt)

**Para volver a un paso** · 01:04 Abrir JupyterLab · 01:49 Dirección del servidor · 02:14 Primera celda · 03:46 Comparación · 04:58 Reiniciar el núcleo.

## 1. En el equipo · ut2-mongo

Si vienes de otro perfil, guarda tus evidencias y ejecuta `python aula.py parar` en Windows o `python3 aula.py parar` en Ubuntu antes de cambiar. Si ya tienes activo `ut2-mongo`, pasa al paso 2.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-mongo
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-mongo
    ```


## 2. Abre el cuaderno desde el equipo


```text
docker compose --profile ut2-mongo exec cuaderno jupyter server list
```


1. Entra en [JupyterLab](http://127.0.0.1:18888). Si te pide el token, copia el valor que sigue a `token=` en la terminal. **No lo incluyas en el cuaderno, las capturas ni la entrega.**
2. Sube `parte-gerencia.ipynb` con el botón de subida del explorador de JupyterLab y ábrelo. Si prefieres escribir las celdas, crea un cuaderno Python 3 vacío.
3. Ejecuta cada celda con **Mayús + Intro** y guarda con **Ctrl + S**.

| Desde dónde accedes | Destino | Dirección |
| --- | --- | --- |
| Navegador del equipo | JupyterLab | `http://127.0.0.1:18888` |
| Python del cuaderno | MongoDB en la red Docker | `mongodb://mongo:27017` |
| Python instalado en el equipo | Puerto publicado de MongoDB | `mongodb://127.0.0.1:27017` |

## 3. Ejecuta las cinco celdas en JupyterLab

### Celda 1 · Comprueba la conexión

Espera una respuesta de ping y 15 documentos. Si el recuento difiere, revisa el perfil y la base antes de continuar.

```python
from pymongo import MongoClient
URI = "mongodb://mongo:27017"
with MongoClient(URI, serverSelectionTimeoutMS=5000) as cliente:
    print(cliente.admin.command("ping"))
    print(cliente.hotel.reservas.count_documents({}))
```

### Celda 2 · Prepara la consulta

Define la agrupación y el orden. Esta celda prepara la lista de etapas y no imprime nada.

```python
consulta = [
    {"$group": {"_id": "$hotel", "noches": {"$sum": "$noches"}}},
    {"$sort": {"_id": 1}}
]
```

### Celda 3 · Recoge las filas

Observa qué contiene cada diccionario. ¿Por qué hay menos filas que reservas?

```python
with MongoClient(URI, serverSelectionTimeoutMS=5000) as cliente:
    reservas = cliente.hotel.reservas
    filas = list(reservas.aggregate(consulta))
print(filas)
```

### Celda 4 · Imprime el parte

Compara por nombre los subtotales con los de la terminal. Distingue las noches del importe medio en euros.

```python
por_hotel = {f["_id"]: f["noches"] for f in filas}
for hotel, noches in por_hotel.items():
    print(f"{hotel}: {noches} noches")
total = sum(por_hotel.values())
print(f"Total: {total} noches")
```

### Celda 5 · Contrasta las reservas de Laredo

Suma las tres estancias a mano. El orden de lectura puede variar. Comprueba después si la suma coincide con el parte.

```python
with MongoClient(URI, serverSelectionTimeoutMS=5000) as cliente:
    documentos = cliente.hotel.reservas.find(
        {"hotel": "Laredo"}, {"_id": 0, "noches": 1}
    )
    estancias = [doc["noches"] for doc in documentos]
print("Estancias de Laredo:", estancias)
assert estancias and sum(estancias) == por_hotel.get("Laredo"), "Revisa Laredo"
print("Laredo coincide con el parte:", sum(estancias), "noches")
```

## 4. Contrasta los dos informes

En la **terminal del equipo**, ejecuta el comprobador y busca la sección «Noches por hotel». El cuaderno ordena por nombre y el programa de gerencia por noches de mayor a menor. Compara los hoteles por su nombre y distingue las noches del importe medio por reserva en euros.


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-mongo
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-mongo
    ```


## 5. Prepara el relevo

Completa la tabla del cuaderno. Guarda el trabajo, reinicia el núcleo y ejecuta todas las celdas en orden. Si aparece `NameError`, revisa en qué celda se define la variable y si se ejecuta antes de utilizarla.

Guarda de nuevo el cuaderno con sus resultados y descarga el archivo `.ipynb` desde el explorador de JupyterLab. Para practicar una operación con varios documentos, vuelve al [conjunto de réplicas](replicas.md).

## Tu evidencia

Entrega el cuaderno, una comprobación por hotel y la explicación de por qué cambia la dirección del servidor. Sin modificar la colección, calcula qué pasaría con el subtotal de Laredo y el total del grupo si mañana entrara una reserva de dos noches en Laredo.

??? success "Contrasta tu interpretación"
    Las 15 reservas suman 46 noches. Comillas aporta 4, Laredo 11, Noja 4, Potes 13, Reinosa 6 y Santander 8. En el contenedor, `localhost` apunta al propio cuaderno y `mongo` identifica al servidor dentro de Docker.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
