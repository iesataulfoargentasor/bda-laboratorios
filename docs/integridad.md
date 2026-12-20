# 3.5 · Un bloque, dos escenarios

**¿Cómo distingues una réplica solicitada de dos copias que ya existen?**

[Preparación inicial](empezar.md) · [3.5 Mantenimiento](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/mantenimiento/)


## Vídeo · ¿Ya tenemos dos copias del cierre?

El equipo de guardia ha pedido dos copias. Antes de abrir el panel de Laredo, dirección quiere saber **qué fichero se ha replicado y dónde está cada copia**. En estos 5 minutos y 30 segundos aprenderás a leer el informe de un bloque y a justificar tu respuesta.

<video controls playsinline preload="none" poster="../guia-integridad-portada.jpg" aria-label="Un bloque, dos escenarios de replicación en HDFS" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-integridad.mp4" type="video/mp4">
  <track kind="captions" src="../guia-integridad.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-integridad.mp4) · [Transcripción con tiempos](guia-integridad.txt) · [Subtítulos](guia-integridad.es.srt)

**Pausas para practicar**

- **01:45** · Localiza el bloque del candidato y guarda su estado inicial.
- **02:27** · ¿Qué dato perderías si solo anotaras `HEALTHY`?
- **03:13** · Si sigues la integradora, comprueba qué debes guardar antes de cambiar de perfil.
- **03:56** · Busca por separado las ubicaciones del aprobado y del candidato.
- **04:40** · ¿Por qué pueden coincidir ambas descargas con sus originales y dar totales distintos?

## A · Una réplica pendiente

Usa **ut2-hadoop**, con un único DataNode. Elige un recorrido.

- **Práctica integradora.** Mantén abierto el Bash de 3.3 y sigue los pasos 1 a 4 de [mantenimiento](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/mantenimiento/). Conserva tus variables `T` y `R`. Omite el arranque y la preparación del ensayo independiente.
- **Ensayo independiente.** Inicia el perfil desde la raíz de `bda-laboratorios` en tu equipo y abre Bash como se muestra a continuación.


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
```

**Antes del cambio**, confirma que hay un DataNode vivo. Guarda la ruta y la línea del bloque con su identificador `blk_…`, el número de réplicas vivas (`Live_repl`) y la ubicación.

```bash
echo "$R"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```

**Durante el cambio**, pide dos copias en total. Vuelve a buscar el mismo bloque.

```bash
hdfs dfs -setrep 2 "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```


Anota el objetivo y las ubicaciones. Evita `-w` porque con un solo DataNode no puedes alcanzar el objetivo. En el [ensayo de mantenimiento](https://github.com/iesataulfoargentasor/bda_2026_2027/actions/runs/50390760671/job/155467804352), `HEALTHY` aparece junto a `replication=2` y `Live_repl=1`. El bloque sigue disponible, pero falta una copia.

**Después del cambio**, devuelve el candidato al factor inicial en la misma terminal. Comprueba qué valor cambia y cuál se mantiene.


```bash
hdfs dfs -setrep 1 "$R/candidato.csv"
hdfs fsck "$R/candidato.csv" -files -blocks -locations
```


!!! warning "Si continúas el caso manual hasta 3.6"
    Completa la [restauración manual de 3.6](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/migracion/) y [copia tus evidencias al equipo](recuperacion.md) antes de pasar a B. Detener los servicios cierra Bash y se pierden sus variables.

## B · Dos copias verificadas

Sal de Bash con `exit`. En el equipo cambia de perfil. El comprobador crea una ruta nueva, solicita dos réplicas del **aprobado** y deja una del candidato.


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


El lanzador comprueba que haya tres DataNodes vivos. Para verlos, ejecuta esta orden desde tu equipo.

```bash
docker compose --profile ut3-integridad exec namenode hdfs dfsadmin -report
```

Abre [el explorador HDFS](http://127.0.0.1:9870) y localiza la ruta `/aula/tmp.…` impresa por el comprobador. En la salida de `fsck` busca dos ubicaciones distintas **para el mismo bloque del aprobado**. Contrasta el resultado con la [ejecución del vídeo](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/runs/50615728346/job/156181966476). Las direcciones y rutas pueden cambiar. En el aula, los DataNodes comparten el mismo ordenador físico.

## Tu evidencia

Completa esta tabla con la salida de tu ensayo. Identifica el fichero por su ruta completa y anota los DataNodes que aparecen para cada bloque.

| Momento | Fichero y ruta | Bloque | Objetivo | Live_repl | Ubicaciones | Estado |
|---|---|---|---|---|---|---|
| A · Antes | Candidato | | | | | |
| A · Durante | Candidato | | | | | |
| A · Después | Candidato | | | | | |
| B | Aprobado | | | | | |
| B | Candidato | | | | | |

Debajo, indica qué versión autorizarías para el panel. Justifica por separado qué demuestra el informe de bloques y qué demuestra la comparación con el cierre de Finanzas.

??? success "Contrasta tu interpretación"
    En A, volver a uno elimina la petición pendiente sin crear otra copia. En B, Live_repl=2 acredita dos réplicas del aprobado. Replicar un candidato incorrecto conservaría también su error.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
