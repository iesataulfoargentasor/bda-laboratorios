# 3.5 · Un bloque, dos escenarios

**¿Cómo distingues una réplica solicitada de dos copias que ya existen?**

[Preparación inicial](empezar.md) · [3.5 Mantenimiento](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/mantenimiento/)


## A · Una réplica pendiente

Usa **ut2-hadoop**, con un único DataNode. Si vienes del 3.3, mantén tu Bash abierto y sigue los pasos 1 a 4 de [mantenimiento](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/mantenimiento/). Para un ensayo breve independiente inicia el perfil y abre Bash desde el equipo.


=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-hadoop
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-hadoop
    ```



```text
docker compose --profile ut2-hadoop exec namenode bash
```


Solo para el ensayo independiente ejecuta en Bash


```bash
R=/aula/pendiente-$(date +%s)
hdfs dfs -mkdir -p "$R"
hdfs dfs -put /practicas/candidato.csv "$R/"
hdfs dfsadmin -report
hdfs dfs -setrep 2 "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```


Anota el objetivo y las ubicaciones. Evita `-w` porque con un solo DataNode no puedes alcanzar el objetivo. Devuelve el candidato al factor inicial en la misma terminal.


```bash
hdfs dfs -setrep 1 "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```


!!! warning "Si continúas el caso manual hasta 3.6"
    Completa la restauración y copia tus evidencias antes de pasar a B. Detener los servicios cierra Bash y se pierden sus variables.

## B · Dos copias verificadas

Sal de Bash. En el equipo cambia de perfil. El comprobador crea una ruta nueva, solicita dos réplicas del **aprobado** y deja una del candidato.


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
    python aula.py iniciar ut3-integridad
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut3-integridad
    ```

Cuando el lanzador indique que está listo, ejecuta la comprobación.

=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut3-integridad
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut3-integridad
    ```


Busca tres DataNodes vivos y dos ubicaciones diferentes del bloque de aprobado. Abre [el explorador HDFS](http://127.0.0.1:9870) y localiza la ruta impresa.

## Tu evidencia

Presenta una tabla con fichero, objetivo, ubicaciones, estado y decisión sobre el panel.

??? success "Contrasta tu interpretación"
    En A, volver a uno elimina la petición pendiente sin crear otra copia. En B, Live_repl=2 acredita dos réplicas del aprobado. Replicar un candidato incorrecto conservaría también su error.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
