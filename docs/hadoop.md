# 2.1–2.3 · Hadoop y HDFS

**¿Dónde se guardan las cinco reservas de Laredo?**

[Preparación inicial](empezar.md) · [2.1 Almacenamiento](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/por-que-almacenamiento/) · [2.2 Ecosistema](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/ecosistema/) · [2.3 HDFS](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/hdfs/)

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

Abre [NameNode](http://127.0.0.1:9870) y [YARN](http://127.0.0.1:8088). Identifica el nodo de datos y el de ejecución. En el equipo abre Bash.


```text
docker compose --profile ut2-hadoop exec namenode bash
```


## 3. Sigue el fichero en Bash

El CSV de `/practicas` está montado en modo lectura. Crea una carpeta HDFS distinta por ensayo.


```bash
hdfs getconf -confKey fs.defaultFS
hdfs dfsadmin -report
R=/aula/sesion-$(date +%s)
echo "$R"
hdfs dfs -mkdir -p "$R"
hdfs dfs -put /practicas/reservas.csv "$R/"
hdfs dfs -cat "$R/reservas.csv" | grep Laredo
hdfs fsck "$R/reservas.csv" -files -blocks -locations
```


Suma la cuarta columna de las cinco filas. Sal con `exit` y contrasta en el equipo el resultado de todos los hoteles mediante MapReduce.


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
