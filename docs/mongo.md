# 2.5–2.7 · MongoDB y modelado

**¿Cómo consultarías reservas y opiniones sin duplicar la carga?**

[Preparación inicial](empezar.md) · [2.5 NoSQL](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/nosql/) · [2.6 MongoDB](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/mongodb/) · [2.7 Modelado](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/modelado/)

## Vídeo · ¿Dónde está la noche que falta?

En Hadoop, Laredo sumaba doce noches. En MongoDB aparecen once. Antes de corregir nada, averigua qué reservas incluye cada informe. Pausa el vídeo para ejecutar las consultas y comparar tus resultados.

<video controls playsinline preload="none" poster="../guia-mongo-portada.jpg" aria-label="Práctica de MongoDB y modelado con las reservas de Laredo" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-mongo.mp4" type="video/mp4">
  <track kind="captions" src="../guia-mongo.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-mongo.mp4) · [Transcripción con tiempos](guia-mongo.txt) · [Subtítulos](guia-mongo.es.srt)

**Para volver a un paso** · 01:47 Fechas · 02:09 Reservas de Laredo · 02:53 Agregación · 03:36 Opiniones · 05:00 Sensor.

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


## 2. Desde el equipo abre mongosh

El lanzador importa los JSONL cuando las colecciones están vacías. Usa esta muestra de recepción independientemente del CSV de Hadoop.


```text
docker compose --profile ut2-mongo exec mongo mongosh hotel
```


## 3. En mongosh comprueba la muestra

### Confirma la base y los tipos de datos

Ejecuta cada línea por separado. Debes estar en `hotel`. Compara el número de reservas con el número de entradas cuyo campo `checkin` es de tipo fecha BSON.

```javascript
db.getName()
show collections
db.reservas.countDocuments({})
db.opiniones.countDocuments({})
db.reservas.countDocuments({checkin: {$type: "date"}})
```

Si los recuentos se apartan de las 15 reservas, 6 opiniones y 15 fechas esperadas, revisa la base y las cargas anteriores antes de importar nada.

### Explica la diferencia de Laredo

El primer objeto selecciona el hotel. El segundo limita los campos visibles. Suma las noches que aparecen en la respuesta y compara el número de reservas con el de la [práctica de Hadoop](hadoop.md).

```javascript
db.reservas.find(
  {hotel: "Laredo"},
  {_id: 0, hotel: 1, noches: 1}
)
```

Ahora calcula las noches por hotel. Compara el subtotal de Laredo con tu suma manual.

```javascript
db.reservas.aggregate([
  {$group: {_id: "$hotel", noches: {$sum: "$noches"}}},
  {$sort: {_id: 1}}
])
```

Para obtener también el número de reservas de cada hotel, añade `reservas: {$sum: 1}` junto al acumulador de noches dentro de `$group`, separándolos con una coma.

### Lee las respuestas de los huéspedes

```javascript
db.opiniones.findOne(
  {hotel: "Laredo", titulo: "Vistas al mar"},
  {_id: 0, titulo: 1, comentarios: 1}
)
```

¿Cuántos comentarios contiene esta opinión? Explica si los dejarías dentro del documento o los guardarías en otra colección con una referencia a la opinión. ¿Cambiaría tu elección si hubiera miles de respuestas y moderación independiente?

### Contrasta el parte de gerencia

Sal con `exit` y ejecuta las 30 comprobaciones desde el equipo.


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-mongo
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-mongo
    ```


## 4. Modela en una base independiente

Desde el equipo abre la base del apartado 2.7.


```text
docker compose --profile ut2-mongo exec mongo mongosh hotel_modelado
```


En `mongosh`, comprueba que la base activa es `hotel_modelado`.

```javascript
db.getName()
show collections
```

Prepara los ejemplos **una sola vez**. Si las colecciones de la práctica ya existen, salta esta orden.

```javascript
load("/practicas/preparar_modelado.js")
```

### Agrupa las lecturas de la habitación 214

El sensor de Laredo envía una lectura por minuto. Las 120 medidas se han insertado en orden inverso. Usa el instante de cada lectura para asignarla a su hora UTC, como en el [apartado 2.7](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/modelado/#4-agrupar-120-medidas-sin-perderlas).

!!! warning "Antes de ejecutar el cálculo"
    Confirma que sigues en `hotel_modelado`. La etapa `$out` crea o reemplaza la colección de resultados `medidas_hora`. Las lecturas originales permanecen en `medidas`.

```javascript
db.medidas.countDocuments({})
db.medidas.aggregate([
  {$sort: {ts: 1, _id: 1}},
  {$group: {
    _id: {
      hotel: "$hotel", hab: "$hab", sensor: "$sensor",
      hora: {$dateTrunc: {date: "$ts", unit: "hour", timezone: "UTC"}}
    },
    medidas: {$push: {id: "$_id", ts: "$ts", temp_c: "$temp_c"}},
    suma: {$sum: "$temp_c"},
    n: {$sum: 1}
  }},
  {$set: {temp_media: {$divide: ["$suma", "$n"]}}},
  {$out: "medidas_hora"}
])
```

### Comprueba las dos horas

Consulta los resúmenes y contrasta los identificadores con las lecturas originales. ¿Por qué una medida duplicada y otra perdida podrían pasar inadvertidas si solo contaras documentos?


```javascript
db.medidas_hora.countDocuments({})
db.medidas_hora.find({}, {medidas: 0}).sort({"_id.hora": 1})
load("/practicas/comprobar_buckets.js")
```



## Tu evidencia

Guarda el agregado por hotel, la comprobación de las fechas y tu decisión sobre los comentarios. Incluye los dos resúmenes horarios y la salida del comprobador. Sal con `exit` antes de cambiar de perfil.

??? success "Contrasta tu interpretación"
    Hay 15 reservas con fecha BSON y 6 opiniones. Las reservas suman 46 noches. Las 62 corresponden a otra muestra.

    Laredo tiene tres reservas de 3, 2 y 6 noches en MongoDB. Las cinco del CSV de Hadoop suman 12. La opinión «Vistas al mar» incluye dos comentarios.

    En la habitación 214 hay 60 lecturas por hora. La media es de 24,5 °C a las 08:00 UTC y 26,5 °C a las 09:00 UTC.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
