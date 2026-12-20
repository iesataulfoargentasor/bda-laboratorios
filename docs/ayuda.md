# Diagnóstico de aula

## Antes de cambiar nada

Desde la carpeta del laboratorio, identifica el proyecto y el primer servicio que falló.


=== "Windows · PowerShell"

    ```powershell
    python aula.py estado
    docker ps -a
    docker compose --profile "*" logs --tail 40
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py estado
    docker ps -a
    docker compose --profile "*" logs --tail 40
    ```


| Síntoma | Qué revisar |
| --- | --- |
| Solo aparece Client | Abre Docker Desktop o revisa el motor de Ubuntu y tu contexto con `docker context show`. |
| No aparece aula.py | Abre la carpeta `bda-laboratorios` que descargaste en [Primeros pasos](empezar.md). |
| Puerto ocupado | Comprueba quién usa 9870, 8088, 19870, 18888 o los puertos de MongoDB. Detén solo tu propio escenario. |
| Hay otro escenario activo | Conserva las evidencias, sal de las consolas, ejecuta `python aula.py parar` y vuelve a iniciar. |
| El nombre mongo no responde | En el equipo usa `127.0.0.1:27017`. En el cuaderno de ut2-mongo usa `mongo:27017`. |
| HDFS tiene menos copias de las solicitadas | Revisa el perfil y las ubicaciones con `hdfs dfsadmin -report` y `hdfs fsck /aula -blocks -locations -files` en Bash. |
| Faltan reservas o sobran documentos | Consulta la base hotel y contrasta los recuentos. No repitas la importación ni borres la base. |

Comparte con el profesor la primera línea del error, el perfil y los pasos previos. Oculta tokens y datos personales. Si encuentras metadatos incompletos, conserva los volúmenes y pide ayuda.

[Consultar el historial de pruebas en Ubuntu](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/workflows/aula.yml)
