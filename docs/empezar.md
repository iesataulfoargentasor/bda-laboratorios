# Tu primera sesión

Necesitas Git, Python 3.9 o posterior y Docker con Compose v2 y contenedores Linux. En Windows abre Docker Desktop y PowerShell. En Ubuntu utiliza una terminal con acceso al motor. La primera descarga requiere Internet.

## 1. Comprueba el equipo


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


En las siguientes sesiones abre la terminal dentro de esa carpeta. Allí deben estar `aula.py`, `compose.yaml` y `practicas`. El repositorio de los apuntes y el stack general no son necesarios para arrancar.


=== "Windows · PowerShell"

    ```powershell
    python aula.py validar
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py validar
    ```


Verás **siete perfiles**. Esta comprobación lee la configuración sin arrancar contenedores.

## 3. Arranca solo el escenario de la sesión

[Elige un apartado de la UT2](ut2.md) o [de la UT3](ut3.md). Cada guía indica qué perfil necesitas. Si ya está activo, continúa con el ejercicio. `iniciar` prepara el escenario, `probar` ejecuta una comprobación y `estado` muestra los servicios.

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
