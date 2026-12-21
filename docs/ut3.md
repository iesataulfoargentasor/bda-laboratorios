# UT3 · Integridad y recuperación del cierre

Son las ocho. Finanzas ha aprobado **62 noches**, pero el panel del grupo hotelero muestra **68**. Los dos ficheros tienen veinte reservas y las mismas claves. ¿Cómo explicarías la diferencia a dirección? ¿Qué fichero le dirías que abra?

[Preparar el equipo](empezar.md) · [Apuntes de la unidad](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/)

## Vídeo · ¿De dónde salen seis noches más?

En **5 minutos y 49 segundos** seguirás una reserva desde el CSV hasta el panel. Verás por qué un fichero puede superar las comprobaciones de HDFS y seguir mostrando un dato incorrecto.

<video controls playsinline preload="none" poster="../guia-ut3-portada.jpg" aria-label="UT3 · Integridad y recuperación del cierre" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-ut3.mp4" type="video/mp4">
  <track kind="captions" src="../guia-ut3.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-ut3.mp4) · [Transcripción con tiempos](guia-ut3.txt) · [Subtítulos](guia-ut3.es.srt)

**Primera pausa · 00:45** · Abre `practicas/aprobado.csv` y `practicas/candidato.csv` sin modificarlos. Busca la reserva 1 de Laredo. Antes de continuar el vídeo, intenta explicar qué cambia y qué control habría pasado por alto el error.

| Para volver a un paso | Minuto |
|---|---|
| Medir el coste de comprobar los datos | 01:06 |
| Elegir recorrido y preparar la terminal | 01:30 |
| Guardar la huella y entender la lectura en HDFS | 02:16 |
| Distinguir las réplicas solicitadas de las disponibles | 03:03 |
| Recuperar el cierre y guardar las evidencias | 03:26 |
| Probar los otros perfiles y comprobar DistCp | 04:12 |
| Comparar Docker con AWS EMR | 04:57 |
| Justificar qué ruta debe leer el panel | 05:19 |

## Cómo recorrer el laboratorio

1. **Empieza en tu equipo.** Compara los CSV y mide el coste de calcular la huella en [3.1 y 3.2](calidad.md). Todavía no necesitas Docker.
2. **Elige el recorrido.** Para un ensayo breve, sigue [Huellas y cliente HDFS](huellas.md). Si vas a entregar la [práctica integradora](recuperacion.md), abre el parte de incidencias y sigue el [paso 1 de los apuntes de 3.3](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/checksums/#paso-1-guardad-la-huella-antes-del-cambio) para guardar la huella antes del cambio.
3. **Mantén abierta la misma terminal Bash** en `ut2-hadoop` desde 3.3 hasta completar la recuperación manual de 3.6. En 3.5 haz primero el escenario A. Anota la ruta recuperada y copia las evidencias al equipo desde otra terminal.
4. **Después de guardar las pruebas**, vuelve al escenario B de [3.5](integridad.md) con `ut3-integridad` y ensaya la [migración entre dos HDFS](migracion.md) con `ut3-migracion`. Detén cada perfil antes de iniciar el siguiente. Cada ensayo crea sus propias rutas.

## Prácticas de la unidad

<div class="grid cards" markdown>

-   **3.1–3.2 · Seis noches de diferencia**

    ---

    ¿Qué control detectaría un cambio de valor si se mantienen las veinte filas?

    [:material-arrow-right: Abrir práctica](calidad.md)

-   **3.3–3.4 · Huellas y cliente HDFS**

    ---

    ¿Qué demuestra una huella tomada antes del incidente?

    [:material-arrow-right: Abrir práctica](huellas.md)

-   **3.5 · Un bloque, dos escenarios**

    ---

    ¿Cómo distingues una réplica solicitada de dos copias que ya existen?

    [:material-arrow-right: Abrir práctica](integridad.md)

-   **3.6 · Recuperación con DistCp**

    ---

    ¿Puedes devolver el cierre desde otro HDFS y verificar sus bytes?

    [:material-arrow-right: Abrir práctica](migracion.md)

-   **3.7 · Integridad vectorial · Opcional**

    ---

    Una opinión cambia en MongoDB. ¿Cómo detectas y corriges una versión antigua en Qdrant sin perder el vínculo con el original?

    [:material-arrow-right: Abrir práctica](integridad-vectorial.md)

-   **Taller · Comparar Docker y AWS EMR**

    ---

    ¿Qué propiedades comprobarías antes de trasladar el cierre a la nube?

    [:material-arrow-right: Abrir práctica](emr.md)

-   **Práctica integradora · Autorizar el panel**

    ---

    ¿Qué ruta debe leer el panel y con qué pruebas lo defenderías?

    [:material-arrow-right: Abrir práctica](recuperacion.md)

</div>
