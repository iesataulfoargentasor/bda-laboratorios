# Taller · Comparar Docker y AWS EMR

**¿Qué propiedades comprobarías antes de trasladar el cierre a la nube?**

[Preparación inicial](empezar.md) · [Taller de configuración](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/emr/)

## Vídeo · ¿Qué fichero lee el panel de las ocho?

Son las 7:40. El cierre recuperado suma 62 noches, pero recepción sigue viendo 68. Antes de repetir la copia, localiza la ruta que utiliza el proceso del panel. ¿Coincide con la que acabas de verificar?

<video controls playsinline preload="none" poster="../guia-emr-portada.jpg" aria-label="Comparar Docker y AWS EMR en el cierre de las ocho" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-emr.mp4" type="video/mp4">
  <track kind="captions" src="../guia-emr.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-emr.mp4) · [Transcripción con tiempos](guia-emr.txt) · [Subtítulos](guia-emr.es.srt)

**Guía de reproducción · 5 min 32 s**

- **01:24** · Decide qué rutas dependen de `fs.defaultFS`.
- **02:34** · Pausa y calcula cuántos bloques y tramos de verificación necesita el CSV.
- **03:39** · Compara la ruta recuperada con la entrada real del proceso simulado.
- **04:44** · Explica cómo recuperarías el cierre al día siguiente.

El vídeo utiliza los datos simulados del [taller de los apuntes](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/emr/). Puedes resolver la incidencia con Docker y el enunciado sin contratar recursos. Registra resultados de EMR real solo si dispones de una sesión autorizada.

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


## 2. Recoge la configuración local

Desde la raíz de `bda-laboratorios`, abre Bash dentro del contenedor.


```text
docker compose --profile ut2-hadoop exec namenode bash
```



Ejecuta estas consultas en Bash y guarda las salidas junto a las órdenes.

```bash
hadoop version
hdfs getconf -confKey fs.defaultFS
hdfs getconf -confKey dfs.replication
hdfs getconf -confKey dfs.blocksize
hdfs getconf -confKey dfs.bytes-per-checksum
hdfs getconf -confKey dfs.checksum.type
hdfs dfsadmin -report
```


## 3. Contrasta los valores

Abre `config.env` en tu equipo y busca las dos primeras propiedades. Completa la tabla con lo que observes en cada entorno. Cuando el archivo no fije un valor, busca el valor efectivo con `getconf`. Guarda la orden y su salida como evidencia.

| Propiedad | Solicitado en `config.env` | Docker observado | EMR real |
|---|---|---|---|
| `fs.defaultFS` | `hdfs://namenode:8020` | … | Pendiente |
| `dfs.replication` | 1 | … | Pendiente |
| `dfs.blocksize` | Sin especificar | … bytes | Pendiente |
| `dfs.bytes-per-checksum` | Sin especificar | … bytes | Pendiente |
| `dfs.checksum.type` | Sin especificar | … | Pendiente |

Compara `dfs.replication` con los DataNodes vivos del informe. Aunque ambos números sean iguales, para comprobar las ubicaciones de un bloque concreto necesitas la [consulta de 3.5](integridad.md).

??? question "¿Cuántas sumas necesita un fichero de 522 bytes?"
    Con bloques de 128 MiB y 512 bytes por suma, el fichero ocupa un bloque y necesita dos tramos de verificación. El primero cubre 512 bytes y el segundo, los 10 restantes. Repite el cálculo con tus valores.

## 4. Resuelve la incidencia de las 7:40

En el **caso simulado**, hay un nodo principal, dos nodos `core` y dos `task`. El cliente tiene configurado `fs.defaultFS = hdfs://hotel:8020`. El clúster termina a las 8:15.

| Evidencia | Ruta de ejemplo | Resultado |
|---|---|---|
| Recuperación en HDFS | `/recuperado/aprobado.csv` | Dos ubicaciones y 62 noches |
| Entrada del proceso | `s3://hotel-ejemplo/entrada/candidato.csv` | 68 noches |
| Versión protegida | `s3://hotel-ejemplo/cierres/lote-023/aprobado.csv` | Lectura por el proceso pendiente |

¿Bastaría con aumentar la replicación en HDFS? Decide qué versión verificarías, con qué permisos y qué respaldo necesitarías cuando termine el clúster. Distingue **pendiente** cuando aún falta una prueba de **no aplicable** cuando una propiedad de HDFS no describe el objeto de S3.

## Tu evidencia

Prepara cuatro fichas breves. Oculta credenciales, cuentas, depósitos reales, direcciones y rutas privadas en las capturas.

1. **Entorno.** Identifica la versión y explica qué nodos almacenan bloques.
2. **Configuración.** Contrasta una propiedad solicitada con su valor efectivo.
3. **Entrada.** Identifica la ruta que recibe el proceso, la versión, la huella y los totales que comprobarías antes de abrir el panel.
4. **Continuidad.** Explica dónde conservarías el cierre y el manifiesto y qué prueba de recuperación quedaría pendiente.

??? success "Contrasta tu interpretación"
    Los resultados locales describen el sistema consultado. No acreditan la configuración de un clúster EMR ni una política de réplicas de S3.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
