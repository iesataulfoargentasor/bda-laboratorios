# 2.4 · MapReduce y YARN

**¿Cambia el resultado cuando añades un segundo trabajador?**

[Preparación inicial](empezar.md) · [2.4 Computación distribuida](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/computacion-distribuida/)

## Vídeo · ¿Acabaremos antes con dos trabajadores?

Gerencia quiere adelantar el cierre de las ocho. Antes de recomendar un cambio, comprueba tres cosas. ¿Coinciden las cifras de cada hotel? ¿Han trabajado los dos nodos? ¿Cuánto ha tardado el cálculo?

<video controls playsinline preload="none" poster="../guia-distribuido-portada.jpg" aria-label="Práctica de MapReduce y YARN con uno y dos trabajadores" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-distribuido.mp4" type="video/mp4">
  <track kind="captions" src="../guia-distribuido.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-distribuido.mp4) · [Transcripción con tiempos](guia-distribuido.txt) · [Subtítulos](guia-distribuido.es.srt)

**Para volver a un paso** · 01:05 Un trabajador · 02:05 Dos trabajadores · 03:03 Localizar tareas · 04:07 Calcular la mediana.

Los identificadores y los resultados de control proceden de las pruebas de [un trabajador](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/runs/50615728346/job/156181966453) y [dos trabajadores](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/runs/50615728346/job/156181966433). El reparto y los tiempos del ejemplo son ilustrativos. Registra tus propias observaciones.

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


## 2. Establece la referencia en el equipo


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-hadoop
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-hadoop
    ```


Guarda el identificador que empieza por `application_` y el resultado por hotel. Mientras se ejecuta el trabajo, abre [YARN](http://127.0.0.1:8088), selecciona la aplicación y sigue el enlace de seguimiento. Anota el identificador de cada intento de tarea y el nodo donde se ejecutó. Cierra las consolas de los contenedores antes de cambiar de perfil.


=== "Windows · PowerShell"

    ```powershell
    python aula.py parar
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py parar
    ```


## 3. Repite con dos trabajadores


=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-distribuido
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-distribuido
    ```

Cuando el lanzador indique que está listo, ejecuta la comprobación.

=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-distribuido
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-distribuido
    ```


Comprueba `Total Nodes:2`. Guarda el nuevo identificador y compara los cinco subtotales con los de la primera ejecución. Busca los intentos de tarea como en el paso anterior. Si el trabajo termina antes de poder verlos, repite la observación con la entrada grande.

!!! question "¿Qué demuestra cada dato?"
    Dos nodos registrados indican que hay dos trabajadores disponibles. Para demostrar reparto, localiza tareas de la misma aplicación en ambos. Para demostrar que trabajaron a la vez, comprueba además que sus intervalos de ejecución se solapan.

## 4. Mide el rendimiento con una entrada mayor

Genera el fichero una sola vez en el equipo. La orden escribe 4.500.000 reservas en `practicas/reservas_grandes.csv`. Si ya lo tienes, reutilízalo.


=== "Windows · PowerShell"

    ```powershell
    python practicas/generar_reservas_grandes.py --lineas 4500000 --salida practicas/reservas_grandes.csv
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 practicas/generar_reservas_grandes.py --lineas 4500000 --salida practicas/reservas_grandes.csv
    ```


Sigue el [protocolo del apartado 2.4](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/computacion-distribuida/#medir-sin-cambiar-dos-variables-a-la-vez). La orden `probar` usa la muestra pequeña e incluye verificaciones adicionales.

1. Carga la entrada grande en HDFS y conserva la misma ruta, programas y número de reductores para ambos perfiles.
2. En cada perfil haz un calentamiento y tres trabajos medidos. Usa una salida nueva en cada ejecución. Cronometra desde el envío de `mapred streaming` hasta que termina.
3. Fuera del tiempo medido, verifica cada salida con `comprobar_noches.py` y la entrada grande. Las 62 noches corresponden al CSV pequeño.
4. Ordena los tres tiempos válidos de cada perfil y elige el central. Anota las unidades y conserva las medidas originales.

| Perfil | Tiempo 1 (s) | Tiempo 2 (s) | Tiempo 3 (s) | Mediana (s) | Nodos con tareas observadas |
| --- | ---: | ---: | ---: | ---: | --- |
| A · ut2-hadoop | | | | | |
| B · ut2-distribuido | | | | | |

## Tu evidencia

Entrega dos identificadores de aplicación, subtotales, reparto observado y medianas. Explica qué harías si un trabajador quedase ocioso.

??? success "Contrasta tu interpretación"
    Los dos trabajos deben sumar 62 noches. Dos NodeManagers registrados acreditan capacidad disponible. Para afirmar que hubo reparto debes localizar tareas en ambos.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
