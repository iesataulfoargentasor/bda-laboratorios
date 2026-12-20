# 2.4 · MapReduce y YARN

**¿Cambia el resultado cuando añades un segundo trabajador?**

[Preparación inicial](empezar.md) · [2.4 Computación distribuida](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/computacion-distribuida/)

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


Guarda el identificador de aplicación y el resultado por hotel. En [YARN](http://127.0.0.1:8088) identifica los nodos que ejecutaron las tareas. Cierra las consolas antes de cambiar.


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


Comprueba `Total Nodes:2`. Compara los subtotales con los de la primera ejecución. Para medir rendimiento, prepara en el equipo una entrada mayor una sola vez.


=== "Windows · PowerShell"

    ```powershell
    python practicas/generar_reservas_grandes.py --lineas 4500000 --salida practicas/reservas_grandes.csv
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 practicas/generar_reservas_grandes.py --lineas 4500000 --salida practicas/reservas_grandes.csv
    ```


Sigue el [protocolo del apartado 2.4](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/computacion-distribuida/). Reutiliza el mismo fichero, excluye la generación y la carga, haz un calentamiento y mide tres trabajos por configuración. `probar` usa la muestra pequeña e incluye verificaciones adicionales.

## Tu evidencia

Entrega dos identificadores de aplicación, subtotales, reparto observado y medianas. Explica qué harías si un trabajador quedase ocioso.

??? success "Contrasta tu interpretación"
    Los dos trabajos deben sumar 62 noches. Dos NodeManagers registrados acreditan capacidad disponible. Para afirmar que hubo reparto debes localizar tareas en ambos.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
