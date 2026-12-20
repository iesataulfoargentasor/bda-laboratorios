# 3.3–3.4 · Huellas y cliente HDFS

**¿Qué demuestra una huella tomada antes del incidente?**

[Preparación inicial](empezar.md) · [3.3 Sumas de verificación](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/checksums/) · [3.4 Cliente y servidores](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/servidor/)

## Vídeo · ¿Qué fichero acabas de comprobar?

La reserva 1 de Laredo sigue mostrando nueve noches en el candidato. Sin embargo, la terminal indica `aprobado.csv: OK`. ¿Cómo pueden ser ciertas las dos cosas? Sigue los nombres y las rutas hasta averiguar qué se ha comprobado.

<video controls playsinline preload="none" poster="../guia-huellas-portada.jpg" aria-label="Huellas y cliente HDFS en el cierre de Laredo" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-huellas.mp4" type="video/mp4">
  <track kind="captions" src="../guia-huellas.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-huellas.mp4) · [Transcripción con tiempos](guia-huellas.txt) · [Subtítulos](guia-huellas.es.srt)

**Guía de reproducción · 5 min 42 s**

- **01:02** · Elige entre el ensayo breve y la práctica integradora.
- **02:10** · Detén el vídeo y explica a qué archivo se refiere el `OK`.
- **03:20** · Predice qué ocurrirá al cambiar el nombre de la copia.
- **04:08** · Consulta el sistema por defecto y los DataNodes activos.
- **04:51** · Dibuja quién localiza los bloques y quién entrega los bytes.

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


## 2. Abre Bash dentro del contenedor

Ejecuta esta orden desde la raíz de `bda-laboratorios` en tu equipo. A partir de aquí trabaja en la consola que se abre dentro de `namenode`.


```text
docker compose --profile ut2-hadoop exec namenode bash
```


## 3. Conserva la referencia

Este recorrido breve usa los ficheros ya preparados. Si vas a realizar la práctica integradora, sigue en su lugar el [paso 1 de 3.3](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/checksums/#paso-1-guardad-la-huella-antes-del-cambio) y conserva la terminal hasta terminar 3.6.


```bash
T=$(mktemp -d /tmp/ut3.XXXXXXXX) || exit 1
cd "$T" || exit 1
cp /practicas/aprobado.csv /practicas/candidato.csv .
pwd
ls
```

El punto final de `cp` indica la carpeta actual. Estas copias están en el sistema local del contenedor. Comprueba que ves los dos CSV antes de continuar.

```bash
sha256sum aprobado.csv > cierre.sha256
cat cierre.sha256
sha256sum -c cierre.sha256
```

**Primera pausa.** Lee el nombre que aparece en `cierre.sha256`. ¿A qué fichero se refiere el `OK`? Conserva el manifiesto original. Usar `>` de nuevo sobre la misma ruta sustituiría su contenido.

## 4. Contrasta el candidato

```bash
sha256sum aprobado.csv candidato.csv
diff -u aprobado.csv candidato.csv
echo "$?"
```


Compara las huellas completas. En el vídeo aparecen abreviadas para que se lean mejor. Después, busca en `diff` las líneas que empiezan por `-1,Laredo` y `+1,Laredo`. La última orden muestra el código de salida de `diff`. Un 0 indica igualdad, un 1 indica diferencias y un valor mayor señala un problema.

**Segunda pausa.** ¿Qué pasará si la copia del candidato tiene el mismo nombre que el aprobado? Haz esta prueba una sola vez en una subcarpeta nueva de `$T`.

```bash
mkdir ensayo
cp candidato.csv ensayo/aprobado.csv
(cd ensayo && sha256sum -c ../cierre.sha256)
```

La verificación debe fallar. Desde `ensayo`, el nombre `aprobado.csv` apunta a la copia del candidato. Los paréntesis hacen que, al terminar, sigas en `$T`. El aprobado original sigue intacto.

## 5. Identifica el papel del cliente HDFS

Sin cerrar Bash, consulta la configuración y el estado del clúster.


```bash
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.bytes-per-checksum
hdfs dfsadmin -report
```


| Consulta | Qué debes anotar |
|---|---|
| `fs.defaultFS` | Dirección usada por defecto. En el laboratorio se configura `hdfs://namenode:8020`. El puerto 9870 corresponde al explorador web. |
| `dfs.bytes-per-checksum` | Bytes que cubre cada suma. Un bloque puede contener muchos de esos tramos. |
| `dfsadmin -report` | Número de DataNodes vivos. En `ut2-hadoop` se espera uno. |

Estas consultas muestran configuración y estado. Cuando uses `hdfs dfs` para leer un fichero de HDFS, el cliente pedirá al NameNode las ubicaciones de los bloques y recibirá los datos y sus sumas directamente de los DataNodes. Un fichero que ya contenía nueve noches al guardarse puede superar esas verificaciones.

Ejecuta `pwd` y anota la ruta. Si sigues la integradora, conserva esta sesión para [3.5](integridad.md) y la recuperación manual de 3.6.

## Tu evidencia

Guarda el manifiesto, las dos huellas, la diferencia de la reserva 1 y las salidas de las consultas. Dibuja por separado el recorrido de los metadatos y el de los bytes. Explica qué ocurriría si calculases la referencia después del cambio.

??? success "Contrasta tu interpretación"
    El manifiesto de confianza identifica el aprobado. Recalcularlo sobre el candidato solo certificaría esa nueva versión. El host interno del sistema es namenode y su puerto RPC es 8020.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
