# 3.6 · Recuperación con DistCp

**¿Puedes devolver el cierre desde otro HDFS y verificar sus bytes?**

[Preparación inicial](empezar.md) · [3.6 Migración](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/migracion/)


## 1. Decide qué estás comprobando

Si vienes de 3.5 con las variables `T` y `R`, completa primero la [restauración manual](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/migracion/) dentro del mismo HDFS. Conserva tus evidencias. La siguiente práctica añade un HDFS de destino independiente y usa una nueva ruta de ensayo.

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


Guarda la ruta `/aula/tmp.…` de la salida. El [guion de ensayo](https://github.com/iesataulfoargentasor/bda-laboratorios/blob/main/practicas/ensayo.sh) copia con DistCp al destino, compara los bytes, restaura en `recuperado` y vuelve a comparar. Consulta en YARN las dos aplicaciones. Para inspeccionar las rutas abre Bash desde el equipo.


```text
docker compose --profile ut3-migracion exec namenode bash
```



```bash
hdfs dfs -ls -R hdfs://destino:8020/aula
hdfs dfs -ls -R hdfs://namenode:8020/aula
```



## Tu evidencia

Identifica la ruta restaurada y justifica qué versión autorizarías para el panel.

??? success "Contrasta tu interpretación"
    El recorrido usa dos espacios de nombres y volúmenes distintos, alojados en el mismo ordenador. El ensayo no demuestra supervivencia frente a la pérdida de ese equipo.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
