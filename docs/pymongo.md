# 2.9 · El parte desde JupyterLab

**¿Cómo enviarías a gerencia un resultado reproducible?**

[Preparación inicial](empezar.md) · [2.9 Python y MongoDB](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/pymongo/)

## 1. En el equipo · ut2-mongo

Si vienes de otro perfil, guarda tus evidencias y ejecuta `python aula.py parar` antes de cambiar. Si ya tienes este perfil activo, continúa.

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


Entra en [JupyterLab](http://127.0.0.1:18888) y utiliza el token que muestra tu terminal. No lo compartas. Abre un cuaderno Python y guarda una primera celda.

## 3. Ejecuta en la celda


```python
from pymongo import MongoClient
with MongoClient("mongodb://mongo:27017", serverSelectionTimeoutMS=5000) as cliente:
    filas = list(cliente.hotel.reservas.aggregate([
        {"$group": {"_id": "$hotel", "noches": {"$sum": "$noches"}}},
        {"$sort": {"_id": 1}}
    ]))
    print(filas)
    print(sum(f["noches"] for f in filas))
```


Contrasta en el equipo con el script de gerencia. En el cuaderno se usa `mongo:27017`. En un programa del PC se usa `127.0.0.1:27017`.


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-mongo
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-mongo
    ```


Para probar una operación con varios documentos pasa al [conjunto de réplicas](replicas.md).

## Tu evidencia

Entrega el cuaderno y una comprobación por hotel. Explica por qué cambia la dirección del servidor.

??? success "Contrasta tu interpretación"
    El agregado suma 46 noches. En el contenedor localhost apunta al propio cuaderno y el nombre mongo identifica al servidor dentro de Docker.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
