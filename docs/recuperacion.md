# Práctica integradora · Autorizar el panel

**¿Qué ruta debe leer el panel y con qué pruebas lo defenderías?**

[Preparación inicial](empezar.md) · [Enunciado y evaluación](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/practica-integradora/)


## Vídeo · ¿Autorizamos el panel de las ocho?

Son las 7:40. Finanzas cerró a las 23:00 con 62 noches y recepción ve 68. Tu equipo tiene que decidir si puede abrir el panel. Prepara una ruta recuperada, un procedimiento que pueda repetir el siguiente turno y una decisión para dirección.

<video controls playsinline preload="none" poster="../guia-recuperacion-portada.jpg" aria-label="Práctica integradora de la UT3 para autorizar el panel de las ocho" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-recuperacion.mp4" type="video/mp4">
  <track kind="captions" src="../guia-recuperacion.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-recuperacion.mp4) · [Transcripción con tiempos](guia-recuperacion.txt) · [Subtítulos](guia-recuperacion.es.srt)

**Guía de reproducción · 5 min 50 s**

- **01:29** · Predice qué control detectará dos cambios que se compensan.
- **01:53** · Dibuja por separado el recorrido de los metadatos y el de los bytes.
- **02:38** · Decide qué demuestra una lectura correcta de la versión candidata.
- **03:24** · Identifica cuándo detener el cronómetro de la recuperación.
- **04:34** · Calcula el margen disponible para comprobar los lotes.
- **05:24** · Prepara la respuesta de cinco líneas para dirección.

## 1. Abre el parte

Anota en cada paso la hora, orden, ruta, resultado, interpretación y lo que queda por demostrar. Empieza por [calidad y coste](calidad.md).

| Fase del enunciado | Evidencia para la defensa |
|---|---|
| 1 · Reconstrucción (a) | Comprueba las claves del 1 al 20, los subtotales por hotel y el primer cambio por identificador. En otra copia del aprobado, realiza la prueba del intercambio de noches. |
| 2 · Escritura (d) | Dibuja la intervención del cliente, el NameNode y los DataNodes. Señala dónde se calculan los CRC. Antes de pedir dos réplicas, anota tu predicción con un solo DataNode. |
| 3 · Recuperación (c) | Conserva las tres versiones, las lecturas completas, las huellas y el tiempo hasta terminar la conciliación. |
| 4 · Coste (b) | Separa las mediciones de tu equipo de la estimación para el hotel. Explica qué riesgo añaden las transferencias y cómo organizarías la comprobación. |

## 2. Mantén una sesión manual

Usa `ut2-hadoop` sin cambiar de perfil ni cerrar Bash. Sigue los apuntes en este orden.

1. En [3.3](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/checksums/#paso-1-guardad-la-huella-antes-del-cambio), guarda `cierre.sha256` **antes de crear el candidato**. Conserva el manifiesto original.
2. En [3.4](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/servidor/), contrasta tu dibujo con la escritura en HDFS. En [3.5](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/mantenimiento/), registra el bloque antes, durante y después del cambio de réplicas. Devuelve el candidato al factor 1.
3. En [3.6](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/migracion/#restauracion-que-si-podeis-ensayar-en-clase), ejecuta la restauración manual cronometrada. Comprueba la descarga, la huella, las claves y los totales. Pide a un compañero que repita el procedimiento con carpetas nuevas.

En Bash, comprueba que `pwd` coincide con `T`, la carpeta local del contenedor. `R` identifica el directorio de HDFS. La última orden muestra la ruta que debes documentar después de comprobar el fichero.


```bash
pwd
echo "$T"
echo "$R"
echo "$R/recuperado/aprobado.csv"
```


Desde otra terminal del equipo, sustituye el ejemplo por la ruta real de `T`. Elige un destino nuevo en tu ordenador.


```text
docker compose --profile ut2-hadoop cp namenode:/tmp/ut3.XXXXXXXX ./evidencias-ut3
```


Abre la carpeta copiada y verifica su contenido. Guarda aparte las salidas de consola y la medición local. Copiar `T` no exporta las rutas HDFS ni el historial de la terminal.

## 3. Distingue la restauración de las ampliaciones

Tras guardar la evidencia, contrasta [las réplicas efectivas](integridad.md) y [la copia entre clústeres](migracion.md). Las rutas de esas pruebas son independientes. Presenta la ruta de tu propia recuperación manual.

Completa esta tabla con las salidas de tu sesión. Registra el algoritmo y el valor que devuelve Hadoop por separado. Compara el SHA-256 de cada descarga con el manifiesto de Finanzas.

| Versión | Ruta HDFS real | Bloque y ubicaciones | Lectura completa y suma HDFS | SHA-256 frente al cierre | Decisión |
|---|---|---|---|---|---|
| Aprobada | | | | | |
| Candidata | | | | | |
| Recuperada | | | | | |

## 4. Calcula si llegas a las ocho

En el equipo, [mide el coste local con 8 y 64 MiB](calidad.md). Conserva todas las pasadas y compara las medianas de tiempo real y CPU. Distingue estos tiempos del espacio que ocupan los CRC y las réplicas.

En el supuesto de Finanzas hay **dos lotes de 250 GB**. El primero quedó validado e inmutable a medianoche. El segundo termina a las 7:40. Hay 250 MB/s de lectura en total y el panel necesita 4 minutos para recalcularse.

Descuenta el recálculo del margen disponible. Estima la hora de apertura si relees un lote y si relees ambos. Usa unidades decimales y justifica qué comprobaciones puedes aprovechar sin perder garantías.

## Tu evidencia

Redacta cinco líneas para dirección. Incluye el indicador afectado, el alcance, la prueba de la causa, la ruta autorizada o pendiente y la hora prevista. Si no puedes confirmar el cierre a tiempo, identifica una alternativa provisional con su hora de corte. Revisa las [evidencias del RA3](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/ra3/) y las instrucciones de Moodle antes de entregar.

??? success "Contrasta tu interpretación"
    Comprueba que has conciliado los subtotales con Finanzas, guardado ambas versiones, contrastado la huella y devuelto el candidato al factor inicial.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
