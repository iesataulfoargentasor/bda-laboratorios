# Big Data Aplicado · Laboratorios del grupo hotelero

**[Abrir la guía de prácticas](https://iesataulfoargentasor.github.io/bda-laboratorios/)** · [Primeros pasos](https://iesataulfoargentasor.github.io/bda-laboratorios/empezar/) · [UT2](https://iesataulfoargentasor.github.io/bda-laboratorios/ut2/) · [UT3](https://iesataulfoargentasor.github.io/bda-laboratorios/ut3/)

**IES Ataúlfo Argenta · Curso de especialización en IA y Big Data · 2026/27**

[UT2 · Almacenamiento y procesamiento](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/) · [UT3 · Integridad y mantenimiento](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/) · [Pruebas automáticas](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/workflows/aula.yml)

A las ocho, dirección quiere conocer las noches reservadas por hotel. En la UT2 calcularás el cierre y comprobarás si obtienes el mismo resultado al repartir el trabajo. En la UT3 investigarás por qué el panel de dirección muestra seis noches más que el cierre de Finanzas. Tu decisión final será qué fichero publicar y cómo demostrar que se ha recuperado bien.

## Primera clase · de cero al primer informe

Necesitas Git, Python 3.9 o posterior y Docker con Compose v2 en modo de contenedores Linux. En Windows abre Docker Desktop y PowerShell. En Ubuntu abre una terminal y sustituye `python` por `python3`. En Windows también puedes usar `py`. La primera descarga necesita Internet y tarda varios minutos.

**1. Comprueba el equipo.** Busca Client y Server en la salida de Docker. Si solo aparece Client, resuelve primero el arranque del motor.

```text
docker version
docker compose version
python --version
git --version
```

**2. Descarga una sola vez.** En sesiones posteriores abre la terminal dentro de la misma carpeta.

```text
git clone https://github.com/iesataulfoargentasor/bda-laboratorios.git
cd bda-laboratorios
python aula.py validar
```

Verás los servicios de diez perfiles, los siete originales y tres de ampliación opcional. Esta orden solo revisa la configuración. Los laboratorios usan su propia red y sus propios volúmenes. Antes de empezar, comprueba con `docker ps` que otro Hadoop no esté utilizando 9870 y 8088. No hace falta arrancar el [stack general](https://iesataulfoargentasor.github.io/bigdata-stack-docker/).

**3. Arranca Hadoop.** Haz una predicción con [reservas.csv](practicas/reservas.csv). ¿Cuántas noches suman las cinco reservas de Laredo?

```text
python aula.py iniciar ut2-hadoop
```

Abre [HDFS](http://127.0.0.1:9870) y [YARN](http://127.0.0.1:8088). Identifica el nodo que guarda bloques y el que ejecuta las tareas.

**4. Comprueba tu respuesta.** La orden guarda una copia en una ruta nueva de HDFS, ejecuta MapReduce y contrasta cada hotel con el CSV.

```text
python aula.py probar ut2-hadoop
```

<details><summary>Contrastar el informe una vez terminada la ejecución</summary>

| Hotel | Noches |
|---|---:|
| Comillas | 11 |
| Laredo | 12 |
| Noja | 15 |
| Potes | 14 |
| Santander | 10 |
| **20 reservas · 5 hoteles** | **62** |

Abre en YARN la aplicación que acabas de ejecutar. Guarda su identificador, la ruta que imprimió el ensayo y el resultado por hotel. ¿Podrían dos errores compensarse y conservar el total del grupo?

</details>

**5. Al terminar o cambiar de escenario**, guarda tus evidencias y detén los servicios de este proyecto. Los volúmenes permanecen disponibles.

```text
python aula.py parar
```

## Elige el laboratorio de tu sesión

Ejecuta `python aula.py iniciar PERFIL` y después `python aula.py probar PERFIL`. Sustituye PERFIL por un nombre de la tabla. Para repetir solo la comprobación, utiliza `probar`. Los ensayos HDFS generan una ruta distinta en cada ejecución.

| Apartado | Perfil | Evidencia que debes interpretar |
|---|---|---|
| 2.2–2.4 | `ut2-hadoop` | Un trabajador de YARN y el cierre por hotel. |
| 2.4 | `ut2-distribuido` | Dos NodeManagers registrados y los mismos totales. Mira en qué nodo se ejecutó cada tarea. |
| 2.5–2.7 y 2.9 | `ut2-mongo` | 30 comprobaciones de consultas y parte de gerencia con PyMongo. |
| 2.8 y 2.9 | `ut2-replicas` | Tres miembros del conjunto hotelrs. Prueba de reserva de aparcamiento con transacción y reversión. |
| 2.8 | `ut2-sharding` | Dos shards, corte en Potes, ubicación de rangos y conservación del contenido en las dos estrategias de particionado. |
| 2.10–2.11 · Opcional | `ut2-vectorial` | Vínculo entre el texto de cada opinión en MongoDB y su vector en Qdrant. |
| 2.12 · Opcional | `ut2-retrieval` | Tres primeros resultados, relevancia y filtros por hotel. |
| 3.1–3.5 | `ut3-integridad` | Tres DataNodes. Comprueba las ubicaciones reales, las huellas y el cierre recuperado. |
| 3.6 | `ut3-migracion` | Dos HDFS con volúmenes separados. DistCp copia el cierre al destino y lo restaura en otra ruta del origen. |
| 3.7 · Opcional | `ut3-vectorial` | Detección y corrección de diferencias entre la fuente y el índice vectorial. |

Los perfiles Hadoop comparten el HDFS de origen. Cuando vuelvas al perfil de un solo DataNode, las réplicas almacenadas en los otros dos estarán fuera de línea. Vuelve a `ut3-integridad` para leer esos datos. Los trabajadores comparten un ordenador físico. Un CSV de 20 filas sirve para comprobar el resultado. Para estudiar rendimiento, usa [el generador de varias entradas](practicas/generar_reservas_grandes.py), conserva la misma entrada y compara las medianas de tres ejecuciones tras calentar cada configuración.

## UT2 · Consultar reservas desde recepción

MongoDB utiliza **otra muestra** de 15 reservas, 6 opiniones y 46 noches. Las fechas del JSONL deben importarse como fechas BSON. El lanzador solo carga colecciones vacías.

```text
python aula.py iniciar ut2-mongo
python aula.py probar ut2-mongo
```

Para abrir JupyterLab, consulta tu token en la terminal y úsalo en [JupyterLab local](http://127.0.0.1:18888). No compartas ese token. Guarda los cuadernos en la carpeta inicial de Jupyter.

```text
docker compose --profile ut2-mongo exec cuaderno jupyter server list
```

Pega esta celda en un cuaderno nuevo. Desde el contenedor se usa el nombre del servicio. Desde tu equipo la dirección es `mongodb://127.0.0.1:27017`.

```python
from pymongo import MongoClient
with MongoClient("mongodb://mongo:27017") as cliente:
    for fila in cliente.hotel.reservas.aggregate([
        {"$group": {"_id": "$hotel", "noches": {"$sum": "$noches"}}},
        {"$sort": {"_id": 1}}
    ]):
        print(fila)
```

Para 2.7, abre `docker compose --profile ut2-mongo exec mongo mongosh hotel_modelado` y ejecuta `load('/practicas/preparar_modelado.js')` una sola vez. Sigue los ejercicios de [modelado](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/modelado/) antes de cargar `comprobar_buckets.js`.

En `ut2-replicas` observa el primario con `docker compose --profile ut2-replicas exec rs-laredo mongosh --eval "rs.status()"`. En `ut2-sharding` usa `docker compose --profile ut2-sharding exec recepcion mongosh hotel` y escribe `sh.status()` antes y después de probar. El primer ensayo mueve el rango y los siguientes verifican su ubicación. El router escucha en 27117. El conjunto de configuración tiene un solo miembro y cada shard tiene dos. Es una topología de enseñanza.

## Ampliación opcional · Opiniones de los huéspedes

¿Puedes encontrar «No pudimos pegar ojo en toda la noche» cuando buscas problemas para descansar? Trabajarás con [24 opiniones ficticias](practicas/datos_opiniones.py) distintas de las seis de la práctica documental. Para empezar, guarda tu trabajo y para el perfil anterior. La primera ejecución necesita Internet para descargar las imágenes y el modelo, que después se ejecuta en CPU.

```text
python aula.py iniciar ut2-vectorial
python aula.py probar ut2-vectorial
```

Sigue [2.10–2.11 · Embeddings y Qdrant](https://iesataulfoargentasor.github.io/bda-laboratorios/vectorial/), [2.12 · Recuperación semántica](https://iesataulfoargentasor.github.io/bda-laboratorios/retrieval/) y [3.7 · Integridad vectorial](https://iesataulfoargentasor.github.io/bda-laboratorios/integridad-vectorial/). Guarda las evidencias antes de cambiar de perfil. El servidor de Jupyter de estos tres perfiles se llama `vectores`.

## UT3 · ¿Qué cierre publicarías?

Antes del ensayo, compara [aprobado.csv](practicas/aprobado.csv) con [candidato.csv](practicas/candidato.csv). Identifica la reserva alterada, explica el efecto en Laredo y anota por qué contar filas resulta insuficiente.

```text
python aula.py iniciar ut3-integridad
python aula.py probar ut3-integridad
```

Busca `Live_repl=2` en el aprobado y `Live_repl=1` en el candidato. Los dos pueden aparecer como HEALTHY. ¿Qué demuestra ese estado y qué debe contrastar Finanzas? Distingue la huella SHA-256 del archivo de la suma calculada por HDFS. Mide el coste local de la verificación en dos tamaños.

```text
python practicas/medir_ut3.py 8 64
```

Para investigar manualmente, abre `docker compose --profile ut3-integridad exec namenode bash`. Desde ahí ejecuta `hdfs dfsadmin -report` y `hdfs dfs -ls /aula`. El directorio local `/practicas` es de solo lectura. Usa `/tmp` para copias temporales. Sal con `exit`.

```text
python aula.py parar
python aula.py iniciar ut3-migracion
python aula.py probar ut3-migracion
```

Compara [origen](http://127.0.0.1:9870) y [destino](http://127.0.0.1:19870). El cierre viaja de `namenode:8020` a `destino:8020`. El ensayo contrasta los bytes del destino y de la copia de retorno en `recuperado`. Guarda las dos rutas y el resultado. El taller de AWS EMR sigue siendo una actividad independiente.

## Si algo falla

- Consulta `python aula.py estado` y `docker compose --profile "*" logs --tail 40`. Oculta los tokens antes de compartir registros.
- Si otro proyecto ocupa un puerto, identifica al propietario con `docker ps -a`. No elimines sus contenedores. Si hay un error al preparar un volumen con datos, conserva el volumen y consulta al profesor.
- No utilices `down -v` para reiniciar una práctica. Los datos se almacenan en volúmenes locales. Copia tus evidencias al equipo antes de abandonar la sesión.
- Para actualizar una copia limpia, detén tu escenario y usa `git pull --ff-only`. Los scripts se ejecutan desde la raíz de este repositorio. Usa las órdenes de inicio de esta guía en lugar de mezclar los archivos Compose de los apuntes.

Los [materiales de prácticas](practicas/) proceden del [repositorio del módulo](https://github.com/iesataulfoargentasor/bda_2026_2027/tree/main/docs/assets/practicas). Los datos son ficticios. El generador de la práctica integradora y su contrato de totales son independientes de las muestras pequeñas.
