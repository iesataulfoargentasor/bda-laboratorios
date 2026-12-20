# Taller · Comparar Docker y AWS EMR

**¿Qué propiedades comprobarías antes de trasladar el cierre a la nube?**

[Preparación inicial](empezar.md) · [Taller de configuración](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/emr/)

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


## 2. Recoge la configuración local

En el equipo abre Bash.


```text
docker compose --profile ut2-hadoop exec namenode bash
```



```bash
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.replication
hdfs getconf -confKey dfs.blocksize
hdfs getconf -confKey dfs.bytes-per-checksum
hdfs dfsadmin -report
```


## 3. Contrasta los valores

Utiliza el taller enlazado y compara propiedad, valor solicitado, valor efectivo y evidencia. Si no tienes una sesión autorizada de AWS, deja la columna remota como pendiente. No necesitas contratar recursos para completar la práctica de Docker.

## Tu evidencia

Explica qué comprobarías en EMR y cómo identificarías si la ruta pertenece a HDFS o a almacenamiento de objetos.

??? success "Contrasta tu interpretación"
    Los resultados locales describen el sistema consultado. No acreditan la configuración de un clúster EMR ni una política de réplicas de S3.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
