# 2.8 · Particiones en Trasmiera y Liébana

**¿Qué cambia al trasladar el rango que empieza en Potes?**

[Preparación inicial](empezar.md) · [2.8 Particiones](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/replicas-shards/)

## Vídeo · ¿Dónde está la reserva de Ana?

Ana llama a recepción para confirmar cinco noches en Santander por 410 €. Acabamos de repartir los datos entre dos grupos de servidores. ¿A cuál se dirigirá la consulta? ¿Cómo demostrarás que la reserva conserva su contenido?

<video controls playsinline preload="none" poster="../guia-sharding-portada.jpg" aria-label="Práctica de particionamiento de MongoDB en Trasmiera y Liébana" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-sharding.mp4" type="video/mp4">
  <track kind="captions" src="../guia-sharding.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-sharding.mp4) · [Transcripción con tiempos](guia-sharding.txt) · [Subtítulos](guia-sharding.es.srt)

**Para volver a un paso** · 02:05 Predicción · 02:30 División y traslado · 03:59 Reserva de Ana · 04:20 Reparto por hash · 04:45 Comprobación.

En la [práctica de réplicas](replicas.md) varios miembros guardaban copias de los mismos datos. Aquí cada grupo (*shard*) guarda una parte de la colección y sus dos miembros mantienen copias de esa parte.

## 1. En el equipo · ut2-sharding

Si vienes del ensayo de réplicas, recupera el servicio detenido antes de cambiar. Guarda las evidencias del perfil anterior y ejecuta `python aula.py parar` en Windows o `python3 aula.py parar` en Ubuntu. Si ya tienes activo `ut2-sharding`, pasa al paso 2.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-sharding
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-sharding
    ```


## 2. Observa la incorporación

Guarda la lista de shards antes y después del registro que imprime el primer arranque. En arranques posteriores pueden aparecer ya registrados.

| Servicio | Función |
| --- | --- |
| `recepcion` | Ejecuta el router `mongos`, que recibe las consultas y las dirige a los grupos correspondientes. |
| `cfg-santander` | Conserva los metadatos del reparto, incluidos los límites de los rangos y sus destinos. |
| `trasmiera` y `liebana` | Son los dos grupos de almacenamiento. Cada uno tiene dos miembros. |

En la terminal del equipo consulta el estado inicial. Busca los dos grupos en la sección de shards. Su registro permite utilizarlos, aunque todavía podrían estar vacíos.


```text
docker compose --profile ut2-sharding exec recepcion mongosh hotel --eval "sh.status()"
```


## 3. Divide y traslada

Antes de ejecutar, dibuja dos intervalos con el corte en Potes. Coloca en ellos Comillas, Laredo, Noja, Potes, Reinosa y Santander. ¿A qué lado pertenece el propio Potes?

Revisa [el guion de reparto](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/reparto.js). El primer ensayo prepara `reservas_rango` y `reservas_hash` con los mismos documentos de `reservas`. En la colección por rangos, `sh.splitAt` establece la frontera y `sh.moveChunk` traslada el intervalo superior a Liébana. El guion ejecuta ambas operaciones. Guarda la línea `Antes del traslado` y el mapa resultante. En repeticiones posteriores el intervalo puede estar ya en su destino.


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-sharding
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-sharding
    ```


## 4. Localiza la reserva de Santander

Desde el equipo entra en el router. Mantén abierta esta consola para los pasos siguientes.


```text
docker compose --profile ut2-sharding exec recepcion mongosh hotel
```


En `mongosh`, comprueba que la primera orden devuelve `isdbgrid`. Localiza `hotel.reservas_rango` en el informe y anota los límites y el grupo de cada rango. El límite inferior se incluye y el superior se excluye.


```javascript
db.hello().msg
sh.status()
db.reservas_rango.getShardDistribution()
```

Consulta la reserva de Ana. La notación `"huespedes.nombre"` permite buscar su nombre dentro de la lista de huéspedes. ¿Coinciden el hotel, el importe y las noches?

```javascript
db.reservas_rango.findOne(
  {hotel: "Santander", "huespedes.nombre": "Ana"},
  {_id: 0, hotel: 1, huespedes: 1, noches: 1, importe: 1}
)
```

## 5. Compara los dos criterios de reparto

En `reservas_rango` la clave es `hotel`. En `reservas_hash` se usa el hash de `_id`. Anota cuántos documentos tiene cada grupo en cada colección. Con una muestra pequeña el reparto por hash puede variar entre instalaciones.

```javascript
db.reservas_rango.getShardDistribution()
db.reservas_hash.getShardDistribution()
```

**¿A qué grupos se envía la consulta?** Ejecuta el mismo filtro sobre ambas colecciones. Busca `shards` y `shardName` en los planes ganadores de `queryPlanner`. En el reparto por hotel, el router conoce el rango de Santander. En el reparto por identificador, el filtro no aporta la clave y debe consultar ambos grupos.

```javascript
db.reservas_rango.find({hotel: "Santander"}).explain("queryPlanner")
db.reservas_hash.find({hotel: "Santander"}).explain("queryPlanner")
```

## 6. Comprueba que se conservan las reservas

Ejecuta el comprobador de solo lectura. Contrasta los identificadores, el contenido, los tipos de los campos principales y las noches por hotel. Guarda sus tres resultados y sal con `exit`.

```javascript
load("/practicas/comprobar-particiones.js")
```



## Tu evidencia

Entrega el dibujo de los dos intervalos, la ubicación de Santander y la consulta de Ana. Adjunta la salida del comprobador y compara los grupos consultados en cada plan. ¿Qué clave elegirías si recepción siempre busca por hotel? ¿Qué inconveniente tendría si nueve de cada diez reservas fueran del mismo establecimiento?

??? success "Contrasta tu interpretación"
    En la colección por rangos, Trasmiera recibe Comillas, Laredo y Noja (7 reservas y 19 noches). Liébana recibe Potes, Reinosa y Santander (8 reservas y 27 noches). La reserva de Ana conserva sus cinco noches y sus 410 €.

    Cada colección conserva los mismos 15 documentos y 46 noches. Sumar las tres triplicaría el recuento. Para concluir que una consulta es más rápida habría que medirla.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
