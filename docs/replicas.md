# 2.8 · Elección de un primario

**¿Puede confirmarse una reserva después del relevo del primario?**

[Preparación inicial](empezar.md) · [2.8 Réplicas](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/replicas-shards/) · [2.9 Transacciones](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/pymongo/)

## Vídeo · ¿Podemos confirmar la siguiente reserva?

Acabas de confirmar dos noches en Laredo. El primario deja de estar disponible y entra una llamada para reservar en Potes. Comprueba qué sucede con la primera reserva y cuándo puedes confirmar la segunda.

<video controls playsinline preload="none" poster="../guia-replicas-portada.jpg" aria-label="Práctica de réplicas de MongoDB y elección de un primario" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-replicas.mp4" type="video/mp4">
  <track kind="captions" src="../guia-replicas.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-replicas.mp4) · [Transcripción con tiempos](guia-replicas.txt) · [Subtítulos](guia-replicas.es.srt)

**Para volver a un paso** · 01:50 Primera reserva · 02:57 Parada · 03:19 Elección · 04:24 Recuperación · 05:07 Aparcamiento.

!!! tip "Adapta los nombres a tu ensayo"
    El vídeo ilustra una elección posible. En el ejemplo, Laredo empieza como primario, Potes permite observar la elección y Noja toma el relevo. Usa los nombres que observes en tu equipo para conectarte, detener y recuperar servicios. Mantén los nombres de los hoteles en las reservas.

## 1. En el equipo · ut2-replicas

Si vienes de otro perfil, guarda tus evidencias y ejecuta `python aula.py parar` en Windows o `python3 aula.py parar` en Ubuntu antes de cambiar. Si ya tienes activo `ut2-replicas`, continúa con el paso 2.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-replicas
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-replicas
    ```


## 2. Observa los miembros desde el equipo


```text
docker compose --profile ut2-replicas exec rs-potes mongosh --eval "rs.status()"
```


El lanzador ya inició el conjunto `hotelrs`. Busca en `members` los campos `name`, `health` y `stateStr`. Espera a que los tres miembros tengan `health: 1`, uno sea `PRIMARY` y dos sean `SECONDARY`. Anota sus nombres y la hora. Para las órdenes de Docker usa el nombre sin el sufijo `:27017`.

## 3. Confirma la reserva y búscala en otra copia

**En el equipo**, abre una consola en el primario observado. El ejemplo supone que es Laredo.

```text
docker compose --profile ut2-replicas exec rs-laredo mongosh
```

**En mongosh**, ejecuta las líneas de una en una. Si la primera devuelve `false`, sal con `exit` y vuelve a localizar el primario.

```javascript
db.hello().isWritablePrimary
use hotel_replica_lab
db.reservas.findOne({_id: "prueba-replica-01"})
db.reservas.findOne({_id: "prueba-replica-02"})
```

Si una búsqueda devuelve un documento, elige dos identificadores nuevos para el ensayo y sustitúyelos en todas las consultas. Cuando ambas búsquedas devuelvan `null`, registra la primera reserva.

```javascript
db.reservas.insertOne(
  {_id: "prueba-replica-01", hotel: "Laredo",
   canal: "web", noches: 2, importe: 124},
  {writeConcern: {w: "majority", wtimeout: 5000}}
)
```

Guarda la confirmación. En este conjunto, dos de los tres miembros forman mayoría. Si vence el plazo de espera de cinco segundos, la escritura podría haberse aplicado. Consulta el identificador y revisa el estado antes de reintentar. Continúa solo con la confirmación de mayoría.

**En otra terminal del equipo**, abre un secundario.

```text
docker compose --profile ut2-replicas exec rs-potes mongosh
```

**En esa segunda consola de mongosh**, comprueba que la primera orden devuelve `true`. Habilita la lectura y busca la reserva. Si la réplica lleva retraso, espera y repite la búsqueda.

```javascript
db.hello().secondary
use hotel_replica_lab
db.getMongo().setReadPref("secondary")
db.reservas.findOne({_id: "prueba-replica-01"})
```

¿Coinciden el hotel, las dos noches y los 124 €? Guarda la salida. Escribe `exit` en ambas consolas.

## 4. Detén el primario y observa la elección

!!! warning "Solo en tu laboratorio Docker"
    Repite el paso 2 justo antes de la parada. Detén únicamente el primario actual y solo si los tres miembros están sanos. Anota qué servicio detienes. Si algo falla o interrumpes el ejercicio, ve al paso 6 para recuperarlo.

**En el equipo**, anota la hora de la parada. Ejecuta este ejemplo solo si `rs-laredo` sigue siendo el primario.

```text
docker compose --profile ut2-replicas stop rs-laredo
```

Consulta el estado desde un miembro activo hasta ver otro `PRIMARY`. Registra la hora de la primera observación y el nombre del elegido. Si detuviste Potes, consulta desde otro miembro.

```text
docker compose --profile ut2-replicas exec rs-potes mongosh --eval "rs.status()"
```


## 5. Confirma una nueva reserva tras el relevo

**En el equipo**, conéctate al nuevo primario. El ejemplo supone que es Noja.

```text
docker compose --profile ut2-replicas exec rs-noja mongosh
```

**En mongosh**, verifica que admite escrituras, que la primera reserva conserva su contenido y que el identificador de la segunda está libre.

```javascript
db.hello().isWritablePrimary
use hotel_replica_lab
db.reservas.findOne({_id: "prueba-replica-01"})
db.reservas.findOne({_id: "prueba-replica-02"})
```

Si todo coincide, confirma la reserva de Potes. Apunta la hora de la confirmación y sal con `exit`.

```javascript
db.reservas.insertOne(
  {_id: "prueba-replica-02", hotel: "Potes",
   canal: "web", noches: 1, importe: 90},
  {writeConcern: {w: "majority", wtimeout: 5000}}
)
```

## 6. Recupera y verifica el miembro detenido

**En el equipo**, arranca el mismo servicio que detuviste en el paso 4.


```text
docker compose --profile ut2-replicas start rs-laredo
```


Repite el paso 2 hasta que los tres miembros estén sanos. Laredo tiene mayor prioridad y puede volver a ser primario. Conéctate al miembro recuperado, aunque ahora sea secundario.

```text
docker compose --profile ut2-replicas exec rs-laredo mongosh
```

**En mongosh**, consulta su copia. Si todavía se está sincronizando, espera y repite la lectura.

```javascript
use hotel_replica_lab
if (db.hello().secondary) db.getMongo().setReadPref("secondary")
db.reservas.find({
  _id: {$in: ["prueba-replica-01", "prueba-replica-02"]}
}).sort({_id: 1})
```

Comprueba el contenido de las dos reservas. ¿Por qué encontrar la de Potes en este miembro demuestra que ha recibido cambios durante la recuperación? Guarda la salida y sal con `exit`.

## 7. Comprueba la última plaza de aparcamiento

Con los tres miembros sanos, ejecuta en el equipo la prueba automática en una base temporal. Observa qué ocurre cuando falta cupo y cuando la inserción falla después de descontar la plaza.


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-replicas
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-replicas
    ```



## Tu evidencia

Adjunta la primera escritura confirmada, la lectura desde el secundario y las dos reservas en el miembro recuperado. Completa este registro con horas de tu ensayo.

| Momento | Hora con segundos | Miembro | Evidencia |
| --- | --- | --- | --- |
| Parada | | | Primario inicial y servicio detenido |
| Elección observada | | | Nuevo primario en `rs.status()` |
| Segunda escritura confirmada | | | Respuesta de `insertOne` |

Calcula desde la parada el tiempo hasta observar al nuevo primario y el tiempo hasta confirmar la segunda reserva. El intervalo entre consultas y la reconexión manual influyen en las medidas. Explica qué ocurriría si fallase el ordenador que aloja los tres contenedores.

??? success "Contrasta tu interpretación"
    La mayoría es dos de tres. La prueba automática comprueba reserva, falta de cupo y reversión. El relevo y su duración se observan manualmente.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
