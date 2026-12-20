# 3.6 · Recuperación con DistCp

**¿Puedes devolver el cierre desde otro HDFS y verificar sus bytes?**

[Preparación inicial](empezar.md) · [3.6 Migración](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/migracion/)


## Vídeo · ¿Podemos recuperar el cierre de las ocho?

Finanzas aprobó 62 noches. El candidato contiene 68. Si copias el fichero equivocado, el viaje puede terminar sin errores y el panel seguirá mostrando seis noches de más. Sigue a `aprobado.csv` desde el origen hasta el archivo y comprueba qué versión vuelve.

<video controls playsinline preload="none" poster="../guia-migracion-portada.jpg" aria-label="Recuperación del cierre de las ocho con DistCp" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-migracion.mp4" type="video/mp4">
  <track kind="captions" src="../guia-migracion.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-migracion.mp4) · [Transcripción con tiempos](guia-migracion.txt) · [Subtítulos](guia-migracion.es.srt)

**Guía de reproducción · 5 min 34 s**

- **00:45** · Distingue la restauración manual de la copia entre dos HDFS.
- **01:28** · Abre las dos pestañas y localiza los puertos.
- **02:56** · Pausa y explica por qué dos ficheros de 522 bytes pueden contener cifras distintas.
- **03:18** · Decide dónde buscarías la carpeta `recuperado`.
- **04:02** · Identifica ambos trabajos en YARN y contrasta sus rutas en Bash.
- **04:45** · ¿Qué ocurriría si se perdiera todo el equipo del aula?

## 1. Decide qué estás comprobando

Si vienes de 3.5 con las variables `T` y `R`, completa primero la [restauración manual](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/migracion/) dentro del mismo HDFS. Anota el valor real de `$R/recuperado/aprobado.csv` y [copia las evidencias al equipo](recuperacion.md) antes de salir de Bash con `exit`. Conserva esa ruta para la integradora.

El ensayo del vídeo utiliza **dos HDFS** y una carpeta nueva. Ejecuta las órdenes de los pasos 2 y 3 en la terminal de tu equipo desde la raíz de `bda-laboratorios`.

## 2. En el equipo, cambia de escenario


=== "Windows · PowerShell"

    ```powershell
    python aula.py parar
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py parar
    ```

Con el escenario anterior detenido, inicia el nuevo perfil.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut3-migracion
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut3-migracion
    ```


Abre ambos exploradores y comprueba que son distintos.

| Función | Dirección en Docker | Explorador |
| --- | --- | --- |
| Origen y vuelta | `hdfs://namenode:8020` | [9870](http://127.0.0.1:9870) |
| Copia de archivo | `hdfs://destino:8020` | [19870](http://127.0.0.1:19870) |

## 3. Comprueba el viaje completo


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut3-migracion
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut3-migracion
    ```


Guarda la ruta `/aula/tmp.…` de tu salida. El [guion de ensayo](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/ensayo.sh) crea una distinta cada vez. En esta tabla, `BASE` representa esa ruta completa.

| Momento | Explorador | Fichero que debes localizar |
|---|---|---|
| Antes de copiar | Origen · 9870 | `BASE/aprobado.csv` |
| Ida | Archivo · 19870 | `BASE/aprobado.csv` |
| Vuelta | Origen · 9870 | `BASE/recuperado/aprobado.csv` |

En [YARN](http://127.0.0.1:8088), relaciona los identificadores de las dos aplicaciones con las líneas `Submitted application` de tu terminal. Anota el estado final de cada una.

En la [ejecución del vídeo](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/runs/50615728346/job/156181966240), cada trabajo copió 522 bytes. **¿Basta con conocer el tamaño?** Cambiar un 3 por un 9 conserva la longitud. Por eso el guion lee el fichero de destino y después el recuperado, y compara cada uno con el aprobado local mediante `cmp`. Si ambas comprobaciones y el resto de órdenes terminan bien, aparece `Comprobación correcta en …`.

## 4. Localiza la copia recuperada

Abre Bash desde la terminal del equipo.


```text
docker compose --profile ut3-migracion exec namenode bash
```



Dentro del contenedor, ejecuta las dos consultas y busca la carpeta que anotaste al iniciar el ensayo.

```bash
hdfs dfs -ls -R hdfs://destino:8020/aula
hdfs dfs -ls -R hdfs://namenode:8020/aula
```



## Tu evidencia

Guarda las tres rutas completas, los dos identificadores de YARN, los estados finales y el mensaje de comprobación. Explica qué demuestra cada prueba.

Para proponer una versión al panel, contrasta los totales con Finanzas (62 noches del grupo, 12 de Laredo). El guion automático comprueba los bytes. Documenta por separado la conciliación de las cifras y si has podido probar la lectura con la identidad del panel. Si falta esa prueba, déjala pendiente.

??? success "Contrasta tu interpretación"
    El recorrido usa dos espacios de nombres y volúmenes distintos, alojados en el mismo ordenador. El ensayo no demuestra supervivencia frente a la pérdida de ese equipo.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
