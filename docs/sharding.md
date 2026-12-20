# 2.8 · Particiones en Trasmiera y Liébana

**¿Qué cambia al trasladar el rango que empieza en Potes?**

[Preparación inicial](empezar.md) · [2.8 Particiones](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/replicas-shards/)

## 1. En el equipo · ut2-sharding

Si vienes de otro perfil, guarda tus evidencias y ejecuta `python aula.py parar` antes de cambiar. Si ya tienes este perfil activo, continúa.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-sharding
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-sharding
    ```


## 2. Observa la incorporación

Guarda la lista de shards antes y después del registro que imprime el primer arranque. El router `recepcion` consulta un servidor de configuración y dos shards de dos miembros. En el equipo consulta el estado inicial.


```text
docker compose --profile ut2-sharding exec recepcion mongosh hotel --eval "sh.status()"
```


## 3. Divide y traslada

Antes de ejecutar, predice a qué rango pertenece Santander. Revisa [el guion de reparto](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/reparto.js). El primer ensayo crea las dos colecciones, divide en Potes y mueve el rango superior a Liébana. Las repeticiones comprueban el estado existente.


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-sharding
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-sharding
    ```


Desde el equipo entra en el router.


```text
docker compose --profile ut2-sharding exec recepcion mongosh hotel
```


En mongosh inspecciona el reparto físico y verifica el contenido.


```javascript
sh.status()
db.reservas_rango.getShardDistribution()
db.reservas_hash.getShardDistribution()
load("/practicas/comprobar-particiones.js")
```



## Tu evidencia

Dibuja los dos intervalos y anota dónde queda Santander. Conserva la salida del comprobador.

??? success "Contrasta tu interpretación"
    Potes pertenece al rango superior, igual que Santander. Las tres colecciones conservan los mismos 15 documentos y 46 noches. El reparto por hash puede ser desigual con tan pocos datos.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
