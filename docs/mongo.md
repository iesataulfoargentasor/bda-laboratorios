# 2.5–2.7 · MongoDB y modelado

**¿Cómo consultarías reservas y opiniones sin duplicar la carga?**

[Preparación inicial](empezar.md) · [2.5 NoSQL](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/nosql/) · [2.6 MongoDB](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/mongodb/) · [2.7 Modelado](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/modelado/)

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


```javascript
db.reservas.countDocuments({})
db.opiniones.countDocuments({})
db.reservas.countDocuments({checkin: {$type: "date"}})
db.reservas.aggregate([{$group:{_id:"$hotel", noches:{$sum:"$noches"}}},{$sort:{_id:1}}])
```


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


En mongosh, prepara los ejemplos **una sola vez**. Si ya existen, consulta las colecciones. Sigue el cálculo de los dos grupos de medidas de 2.7 antes de ejecutar el comprobador.


```javascript
load("/practicas/preparar_modelado.js")
```



```javascript
load("/practicas/comprobar_buckets.js")
```



## Tu evidencia

Guarda el agregado, los tipos de fecha y una decisión justificada sobre incrustar comentarios o referenciarlos.

??? success "Contrasta tu interpretación"
    Hay 15 reservas con fecha BSON y 6 opiniones. Las reservas suman 46 noches. Las 62 corresponden a otra muestra.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
