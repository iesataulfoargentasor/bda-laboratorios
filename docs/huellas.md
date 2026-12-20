# 3.3–3.4 · Huellas y cliente HDFS

**¿Qué demuestra una huella tomada antes del incidente?**

[Preparación inicial](empezar.md) · [3.3 Sumas de verificación](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/checksums/) · [3.4 Cliente y servidores](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/servidor/)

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


## 2. Abre Bash en el equipo


```text
docker compose --profile ut2-hadoop exec namenode bash
```


## 3. Conserva la referencia

Este recorrido breve usa los ficheros ya preparados. Si vas a realizar la práctica integradora, sigue en su lugar el [paso 1 de 3.3](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/checksums/#paso-1-guardad-la-huella-antes-del-cambio) y conserva la terminal hasta terminar 3.6.


```bash
T=$(mktemp -d /tmp/ut3.XXXXXXXX)
cd "$T"
cp /practicas/aprobado.csv /practicas/candidato.csv .
sha256sum aprobado.csv > cierre.sha256
sha256sum -c cierre.sha256
sha256sum candidato.csv
diff -u aprobado.csv candidato.csv
```


El código 1 de `diff` es esperable si hay diferencias. Sin cerrar Bash identifica el sistema de ficheros y observa el papel del cliente.


```bash
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.bytes-per-checksum
hdfs dfsadmin -report
```


La consola está en el contenedor namenode. Desde ella, `hdfs dfs` actúa como cliente. El NameNode localiza los bloques y el DataNode entrega el contenido. Anota `pwd` antes de continuar a [3.5](integridad.md).

## Tu evidencia

Dibuja el recorrido de metadatos y bytes. Explica qué ocurriría si calculases la referencia después del cambio.

??? success "Contrasta tu interpretación"
    El manifiesto de confianza identifica el aprobado. Recalcularlo sobre el candidato solo certificaría esa nueva versión. El host interno del sistema es namenode y su puerto RPC es 8020.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
