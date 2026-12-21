# Tu primera sesión

Al terminar esta sesión podrás arrancar el laboratorio, comprobar por qué **cinco reservas de Laredo suman doce noches** y guardar el resultado antes de parar. Si ya tienes el proyecto, no necesitas descargarlo de nuevo.

## Vídeo · Tu primera sesión de laboratorio

<video controls playsinline preload="none" poster="../guia-empezar-portada.jpg" aria-label="Tu primera sesión en los laboratorios de Big Data Aplicado" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-empezar.mp4" type="video/mp4">
  <track kind="captions" src="../guia-empezar.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-empezar.mp4) · [Transcripción con tiempos](guia-empezar.txt) · [Subtítulos](guia-empezar.es.srt)

**Guía de reproducción · 5 min 28 s**

- **00:43** · Comprueba el equipo y confirma que responde el motor de Docker.
- **01:25** · Descarga el proyecto y localiza la carpeta correcta.
- **02:07** · Valida los perfiles, inicia Hadoop y ejecuta la prueba.
- **03:14** · Busca Laredo y explica el resultado con el CSV.
- **03:58** · Identifica dónde se escribe cada orden.
- **04:20** · Guarda las evidencias, revisa los errores y para el laboratorio.

## 1. Comprueba el equipo

Necesitas Git, Python 3.9 o posterior y Docker con el comando `docker compose` y contenedores Linux. En Windows abre Docker Desktop y PowerShell. En Ubuntu utiliza una terminal con acceso al motor. La primera descarga requiere Internet. Elige la pestaña de tu sistema y ejecuta las órdenes una a una.


=== "Windows · PowerShell"

    ```powershell
    git --version
    python --version
    docker version
    docker compose version
    ```

=== "Ubuntu · Terminal"

    ```bash
    git --version
    python3 --version
    docker version
    docker compose version
    ```


Busca **Client** y **Server**. Si falta Server, [revisa el motor](ayuda.md) antes de continuar. En Windows puedes sustituir `python` por `py` si usas el lanzador.

## 2. Descarga el proyecto una vez


```text
git clone https://github.com/iesataulfoargentasor/bda-laboratorios.git
cd bda-laboratorios
```


En las siguientes sesiones abre la terminal dentro de esa carpeta. Ejecuta `dir` en PowerShell o `ls` en Ubuntu. Debes ver `aula.py`, `compose.yaml` y `practicas`. Si solo ves la carpeta `bda-laboratorios`, entra con `cd bda-laboratorios`. El repositorio de los apuntes y el stack general no son necesarios para arrancar.


=== "Windows · PowerShell"

    ```powershell
    python aula.py validar
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py validar
    ```


Verás **diez perfiles**. El vídeo muestra los siete originales. Se han añadido tres perfiles para la ampliación opcional de opiniones de huéspedes. Esta comprobación lee la configuración sin arrancar contenedores.

| Si tu sesión trata de… | Perfil |
|---|---|
| [2.10–2.11 · Embeddings y Qdrant](vectorial.md) | `ut2-vectorial` |
| [2.12 · Recuperación semántica](retrieval.md) | `ut2-retrieval` |
| [3.7 · Integridad vectorial](integridad-vectorial.md) | `ut3-vectorial` |

Si es tu primera clase, continúa con Hadoop. Para los perfiles vectoriales reserva tiempo y conexión a Internet la primera vez. Además de las imágenes, el laboratorio descarga el modelo de texto para ejecutarlo en la CPU.

## 3. Arranca solo el escenario de la sesión

Para seguir el vídeo, usa `ut2-hadoop`. Si ya estás trabajando en una práctica de [UT2](ut2.md) o [UT3](ut3.md), sigue el perfil que indique su guía. Si está activo, continúa con el ejercicio.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-hadoop
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-hadoop
    ```

Espera al mensaje **Listo**. La primera descarga de imágenes puede tardar varios minutos. A continuación, consulta qué servicios están activos y prueba el procesamiento de las reservas.

=== "Windows · PowerShell"

    ```powershell
    python aula.py estado
    python aula.py probar ut2-hadoop
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py estado
    python3 aula.py probar ut2-hadoop
    ```

Busca `CORRECTO: 20 registros, 5 hoteles, 62 noches.` y la ruta de `Comprobación correcta en /aula/tmp.…`. Guarda la ruta de tu ejecución. Si la prueba falla, conserva el primer error y consulta el [diagnóstico de aula](ayuda.md).

**Pausa para comprobarlo.** Abre `practicas/reservas.csv` sin guardar cambios. Busca las filas de Laredo. ¿Qué representa el 12 que aparece junto al nombre del hotel?

??? success "Contrasta tu respuesta"
    Las reservas 1, 2, 11, 15 y 20 suman 3 + 2 + 1 + 4 + 2 = **12 noches**. Puedes contrastar los cinco hoteles en la [ejecución del vídeo](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/runs/50615728346/job/156181966453).

!!! tip "¿Dónde escribo cada orden?"
    **Equipo** significa PowerShell o terminal en la carpeta del proyecto. **Bash del NameNode** se abre dentro de Docker. **mongosh** interpreta JavaScript y **Jupyter** ejecuta las celdas de Python. Escribe `exit` para salir de Bash o mongosh antes de volver a la terminal del equipo.

## 4. Guarda las evidencias antes de cambiar de perfil

Anota perfil, hora, entrada, orden, resultado e interpretación. Copia al equipo lo que necesites de `/tmp`. Al cambiar de perfil o terminar, sal de las consolas y ejecuta en el equipo


=== "Windows · PowerShell"

    ```powershell
    python aula.py parar
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py parar
    ```


La parada conserva los volúmenes. El origen HDFS es común a varios perfiles. Si un bloque estaba en un DataNode ahora apagado, vuelve al perfil de tres DataNodes para recuperarlo. No borres volúmenes para cambiar de sesión.
