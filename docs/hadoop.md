# 2.1–2.3 · Hadoop y HDFS

**¿Dónde se guardan las cinco reservas de Laredo?**

[Preparación inicial](empezar.md) · [2.1 Almacenamiento](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/por-que-almacenamiento/) · [2.2 Ecosistema](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/ecosistema/) · [2.3 HDFS](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/hdfs/)

## Vídeo · Sigue las reservas de Laredo

Ten la terminal abierta y pausa el vídeo después de cada paso. Vas a comprobar cuántas noches suman las cinco reservas y a localizar el bloque que contiene el fichero completo.

<video controls playsinline preload="none" poster="../guia-hadoop-portada.jpg" aria-label="Práctica guiada de Hadoop y HDFS con las reservas de Laredo" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-hadoop.mp4" type="video/mp4">
  <track kind="captions" src="../guia-hadoop.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-hadoop.mp4) · [Transcripción con tiempos](guia-hadoop.txt) · [Subtítulos](guia-hadoop.es.srt)

**Para volver a un paso** · 01:22 Conexión a HDFS · 02:27 Filtrar Laredo · 03:44 Interpretar el informe · 04:32 Comprobar con MapReduce.

## 1. En el equipo · ut2-hadoop

Si vienes de otro perfil, guarda tus evidencias y ejecuta `python aula.py parar` antes de cambiar. Si ya tienes este perfil activo, continúa.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-hadoop
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-hadoop
    ```


## 2. Identifica los servicios

Abre [NameNode](http://127.0.0.1:9870) y busca el DataNode activo. Después abre [YARN](http://127.0.0.1:8088) y localiza el NodeManager registrado. Deja ambas pestañas abiertas.

En la terminal del equipo, entra en Bash dentro del contenedor con esta orden.


```text
docker compose --profile ut2-hadoop exec namenode bash
```


## 3. Sigue el fichero en Bash

### Comprueba la conexión

Ejecuta estas órdenes en el mismo Bash. Comprueba que la primera devuelve `hdfs://namenode:8020` y que la segunda muestra un DataNode vivo.


```bash
hdfs getconf -confKey fs.defaultFS
hdfs dfsadmin -report
```

### Crea una carpeta y copia el CSV

El original de `/practicas` está montado en modo de solo lectura. Anota la ruta que imprime `echo`. La variable `R` solo estará disponible en esta sesión de Bash.

```bash
R=/aula/sesion-$(date +%s)
echo "$R"
hdfs dfs -mkdir -p "$R"
hdfs dfs -put /practicas/reservas.csv "$R/"
hdfs dfs -ls "$R"
```

### Cuenta las noches y localiza el bloque

Filtra las filas de Laredo y suma la cuarta columna. ¿Qué representa la última columna?

```bash
hdfs dfs -cat "$R/reservas.csv" | grep Laredo
```

Consulta ahora el fichero completo. Busca el tamaño, el número de bloques, las réplicas disponibles (`Live_repl`) y la ubicación del bloque. La dirección del ejemplo del vídeo puede ser distinta en tu equipo.

```bash
hdfs fsck "$R/reservas.csv" -files -blocks -locations
```


## 4. Vuelve al equipo y contrasta el cálculo

Guarda tus resultados y escribe `exit` en Bash. Ya en la terminal del equipo, ejecuta la comprobación de MapReduce. Usa el mismo CSV en una ruta independiente. Busca la aplicación en YARN y compara el subtotal de Laredo con tu suma antes de revisar el total del grupo.


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-hadoop
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-hadoop
    ```



## Tu evidencia

Anota ruta HDFS, tamaño, bloques, ubicaciones y suma de Laredo. Explica qué parte gestiona el NameNode.

??? success "Contrasta tu interpretación"
    El CSV ocupa un bloque y tiene una ubicación en este perfil. Laredo suma 12 noches. El informe del grupo recoge 20 reservas y 62 noches. El NameNode conserva metadatos y el DataNode almacena el bloque.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
